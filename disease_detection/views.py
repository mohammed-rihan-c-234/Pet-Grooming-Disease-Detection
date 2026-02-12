from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .forms import DiseaseCheckForm
from .models import DiseaseCheck
import random
import os
import numpy as np
from django.conf import settings

# --- ML LOADING LOGIC ---
# In a real scenario, load model once at startup to save memory
# try:
#     import tensorflow as tf
#     model = tf.keras.models.load_model(os.path.join(settings.BASE_DIR, 'pet_disease_model.h5'))
#     print("ML Model Loaded Successfully")
# except:
#     model = None
#     print("ML Model not found, using mock predictions")

@login_required
def checkup_dashboard(request):
    history = DiseaseCheck.objects.filter(user=request.user).order_by('-created_at')
    latest = None
    
    if request.method == 'POST':
        form = DiseaseCheckForm(request.POST, request.FILES)
        if form.is_valid():
            checkup = form.save(commit=False)
            checkup.user = request.user
            
            # --- PREDICTION LOGIC ---
            # If we had a real model, we would preprocess the image here
            # img = load_and_preprocess(request.FILES['image'])
            # pred = model.predict(img)
            
            # MOCK PREDICTION (So the app works for you immediately)
            # Replace this with real model calls later
            mock_diseases = {
                'Dog': ['Mange', 'Ringworm', 'Flea Allergy', 'Healthy', 'Hot Spot'],
                'Cat': ['Feline Acne', 'Ear Mites', 'Healthy', 'Ringworm'],
                'Rabbit': ['Ear Mites', 'Sore Hocks', 'Healthy']
            }
            
            animal = form.cleaned_data['animal_type']
            # Simulate prediction based on random choice
            checkup.prediction = random.choice(mock_diseases.get(animal, ['Unknown']))
            checkup.confidence = round(random.uniform(75.0, 99.9), 1)
            
            checkup.save()
            request.session['last_checkup_id'] = checkup.id
            return redirect('checkup_dashboard')
    else:
        form = DiseaseCheckForm()
        last_id = request.session.pop('last_checkup_id', None)
        if last_id is not None:
            latest = DiseaseCheck.objects.filter(id=last_id, user=request.user).first()
        if latest is None:
            latest = history.first()
        
    return render(request, 'disease_detection/checkup.html', {
        'form': form,
        'history': history,
        'latest': latest,
    })
