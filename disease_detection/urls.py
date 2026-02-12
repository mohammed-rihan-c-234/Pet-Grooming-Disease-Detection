from django.urls import path
from . import views

urlpatterns = [
    path('', views.checkup_dashboard, name='checkup_dashboard'),
]