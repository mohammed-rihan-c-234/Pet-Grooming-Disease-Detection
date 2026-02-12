from django.urls import path
from . import views
from django.contrib.auth import views as auth_views

urlpatterns = [
    # Homepage
    path('', views.index, name='index'),
    
    # Authentication
    path('signup/', views.signup_view, name='signup'),
    path('login/', auth_views.LoginView.as_view(template_name='registration/login.html'), name='login'),
    path('accounts/login/', auth_views.LoginView.as_view(template_name='registration/login.html')),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    
    # User Features - Grooming
    path('book/<int:shop_id>/', views.book_appointment, name='book_appointment'),
    path('my-bookings/', views.my_appointments, name='my_appointments'),
    
    # --- NEW: Vet & Health Features ---
    # This path matches the 'book_vet' name used in your checkup.html links
    path('book-vet/', views.book_vet, name='book_vet'), 
    
    # This path handles the health check/disease prediction page
    path('health-check/', views.checkup_dashboard, name='checkup_dashboard'),
    
    # Shop Owner Features
    path('dashboard/owner/', views.owner_dashboard, name='owner_dashboard'),
    path('dashboard/owner/grooming/', views.owner_grooming_appointments, name='owner_grooming_appointments'),
    path('dashboard/owner/vet/', views.owner_vet_appointments, name='owner_vet_appointments'),
]
