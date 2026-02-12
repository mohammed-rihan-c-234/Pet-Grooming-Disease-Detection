from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils import timezone
from django.db.models import Q
from datetime import date as date_cls
from itertools import chain
from operator import attrgetter
# Added Vet, VetAppointment, and DiseasePrediction to imports
from .models import Shop, Appointment, PetType, Service, Breed, Vet, VetAppointment, DiseasePrediction
from .forms import SignUpForm, BookingForm, ShopForm

def index(request):
    # 1. Force Login: If not logged in, go to login page
    if not request.user.is_authenticated:
        return redirect('login')

    # 2. Role-Based Redirects
    if request.user.role == 'owner':
        return redirect('owner_dashboard')
    
    elif request.user.role == 'admin' or request.user.is_superuser:
        return redirect('/admin/') 
    
    # 3. "Home" View for Pet Owners (List of Shops)
    shops = Shop.objects.all()
    return render(request, 'grooming/home.html', {'shops': shops})

def signup_view(request):
    if request.method == 'POST':
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save()
            if user.role == 'owner':
                shop_name = form.cleaned_data.get('shop_name')
                Shop.objects.create(owner=user, name=shop_name, address="Location TBD", distance="New!")
            login(request, user)
            return redirect('index')
    else:
        form = SignUpForm()
    return render(request, 'registration/signup.html', {'form': form})

# --- NEW: Health Check & Disease Prediction Logic ---

@login_required
def checkup_dashboard(request):
    """Handles the disease prediction upload and history display."""
    # Pull prediction history for the logged-in user
    history = DiseasePrediction.objects.filter(user=request.user).order_by('-created_at')
    latest = history.first()

    if request.method == 'POST':
        animal_type = request.POST.get('animal_type')
        image = request.FILES.get('image')

        if not animal_type or not image:
            messages.error(request, "Please provide both animal type and an image.")
            return redirect('checkup_dashboard')

        # --- MOCK PREDICTION LOGIC ---
        # In a real scenario, you would pass 'image' to your ML model here.
        prediction_result = "Healthy / No visible disease"
        confidence_score = 98.2

        # Save to database so it appears in history and can be used for vet booking
        DiseasePrediction.objects.create(
            user=request.user,
            animal_type=animal_type,
            prediction=prediction_result,
            confidence=confidence_score,
            image=image
        )

        messages.success(request, "Health check performed successfully!")
        return redirect('checkup_dashboard')

    return render(request, 'grooming/checkup.html', {
        'history': history,
        'latest': latest
    })

# --- NEW: Vet Booking Logic ---

@login_required
def book_vet(request):
    """Handles the creation of vet appointments and pulls prediction history."""
    # Pull disease history for the dropdown
    history = DiseasePrediction.objects.filter(user=request.user).order_by('-created_at')
    vets = Vet.objects.all()
    pet_types = PetType.objects.all()
    breeds = Breed.objects.all()
    
    # Pre-fill data if redirected from the Health Check page
    initial_disease = request.GET.get('disease', '')
    initial_pet = request.GET.get('pet', '')

    if request.method == 'POST':
        vet_id = request.POST.get('vet')
        vet_obj = get_object_or_404(Vet, id=vet_id)
        
        pet_type_id = request.POST.get('pet_type')
        breed_id = request.POST.get('breed')
        
        pet_type_obj = PetType.objects.get(id=pet_type_id) if pet_type_id else None
        breed_obj = Breed.objects.get(id=breed_id) if breed_id else None
        
        VetAppointment.objects.create(
            user=request.user,
            vet=vet_obj,
            pet_type=pet_type_obj,
            breed=breed_obj,
            user_name=request.POST.get('user_name'),
            pet_name=request.POST.get('pet_name'),
            disease=request.POST.get('disease'),
            date=request.POST.get('date'),
            time=request.POST.get('time')
        )
        
        messages.success(request, f"Appointment successfully booked with Dr. {vet_obj.name}!")
        return redirect('my_appointments')

    context = {
        'history': history,
        'vets': vets,
        'pet_types': pet_types,
        'breeds': breeds,
        'initial_disease': initial_disease,
        'initial_pet': initial_pet
    }
    return render(request, 'grooming/book_vet.html', context)

# --- Existing Grooming Views ---

@login_required
def book_appointment(request, shop_id):
    shop = get_object_or_404(Shop, id=shop_id)
    if request.method == 'POST':
        requested_date_raw = request.POST.get('date')
        requested_time_raw = request.POST.get('time')
        try:
            requested_date = date_cls.fromisoformat(requested_date_raw) if requested_date_raw else None
        except ValueError:
            requested_date = None

        if requested_date is None or requested_date < timezone.localdate():
            messages.error(request, "Please choose a date that is today or later.")
            context = {
                'shop': shop,
                'pet_types': PetType.objects.all(),
                'breeds': Breed.objects.all(),
                'services': Service.objects.all()
            }
            return render(request, 'grooming/booking.html', context)

        pet_type_id = request.POST.get('pet_type')
        breed_id = request.POST.get('breed')
        
        pet_type_obj = PetType.objects.get(id=pet_type_id) if pet_type_id else None
        breed_obj = Breed.objects.get(id=breed_id) if breed_id else None

        appointment = Appointment.objects.create(
            user=request.user,
            shop=shop,
            owner_name=request.POST.get('ownerName'),
            pet_name=request.POST.get('petName'),
            pet_type=pet_type_obj,
            breed=breed_obj,
            date=requested_date_raw,
            time=requested_time_raw
        )
        service_ids = request.POST.getlist('services')
        appointment.services.set(service_ids)
        
        messages.success(request, "Appointment requested successfully!")
        return redirect('my_appointments')
        
    context = {
        'shop': shop,
        'pet_types': PetType.objects.all(),
        'breeds': Breed.objects.all(),
        'services': Service.objects.all()
    }
    return render(request, 'grooming/booking.html', context)

@login_required
def my_appointments(request):
    """View showing both grooming and vet appointments."""
    all_requested = request.GET.get('all') == '1'
    
    grooming_qs = Appointment.objects.filter(user=request.user).order_by('-date', '-time')
    vet_qs = VetAppointment.objects.filter(user=request.user).order_by('-date', '-time')
    
    total_appointments = grooming_qs.count() + vet_qs.count()
    has_more = total_appointments > 5
    
    # Combine and sort appointments by date/time
    if not all_requested:
        # Combine the two querysets and sort by date and time
        combined = sorted(
            chain(grooming_qs, vet_qs),
            key=lambda x: (x.date, x.time),
            reverse=True
        )
        # Separate into grooming and vet appointments from the limited list
        limited_appointments = combined[:5]
        appointments = [apt for apt in limited_appointments if isinstance(apt, Appointment)]
        vet_appointments = [apt for apt in limited_appointments if isinstance(apt, VetAppointment)]
    else:
        appointments = grooming_qs
        vet_appointments = vet_qs

    return render(request, 'grooming/appointments.html', {
        'appointments': appointments,
        'vet_appointments': vet_appointments,
        'total_appointments': total_appointments,
        'has_more': has_more,
        'showing_all': all_requested,
    })

@login_required
def owner_dashboard(request):
    if request.user.role != 'owner':
        return redirect('index')
        
    try:
        shop = request.user.shop
    except Shop.DoesNotExist:
        messages.error(request, "No shop found for this account.")
        return redirect('index')

    appointments = Appointment.objects.filter(shop=shop).order_by('date')
    
    if request.method == 'POST':
        appt_id = request.POST.get('appointment_id')
        action = request.POST.get('action')
        appt = get_object_or_404(Appointment, id=appt_id, shop=shop)
        
        if action == 'confirm':
            appt.status = 'Confirmed'
        elif action == 'decline':
            appt.status = 'Declined'
        elif action == 'complete':
            appt.status = 'Completed'
        appt.save()
        return redirect('owner_dashboard')
        
    return render(request, 'grooming/owner_dashboard.html', {
        'shop': shop, 
        'appointments': appointments
    })

@login_required
def owner_grooming_appointments(request):
    if request.user.role != 'owner':
        return redirect('index')

    try:
        shop = request.user.shop
    except Shop.DoesNotExist:
        messages.error(request, "No shop found for this account.")
        return redirect('index')

    appointments = Appointment.objects.filter(shop=shop).order_by('date', 'time')

    if request.method == 'POST':
        appt_id = request.POST.get('appointment_id')
        action = request.POST.get('action')
        appt = get_object_or_404(Appointment, id=appt_id, shop=shop)

        if action == 'confirm':
            appt.status = 'Confirmed'
        elif action == 'decline':
            appt.status = 'Declined'
        elif action == 'complete':
            appt.status = 'Completed'
        appt.save()
        return redirect('owner_grooming_appointments')

    return render(request, 'grooming/owner_grooming_appointments.html', {
        'shop': shop,
        'appointments': appointments
    })

@login_required
def owner_vet_appointments(request):
    if request.user.role != 'owner':
        return redirect('index')

    vet_appointments = VetAppointment.objects.all().order_by('date', 'time')

    return render(request, 'grooming/owner_vet_appointments.html', {
        'vet_appointments': vet_appointments
    })
