from django.db import models
from django.conf import settings

class DiseaseCheck(models.Model):
    ANIMAL_CHOICES = (
        ('Cat', 'Cat'),
        ('Dog', 'Dog'),
        ('Rabbit', 'Rabbit'),
    )
    
    # We link this to your custom User model automatically
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    animal_type = models.CharField(max_length=20, choices=ANIMAL_CHOICES)
    image = models.ImageField(upload_to='disease_checks/')
    prediction = models.CharField(max_length=100, blank=True)
    confidence = models.FloatField(default=0.0)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.animal_type} - {self.prediction}"