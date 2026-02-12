from django.db import models
from django.contrib.auth.models import AbstractUser, Group, Permission
from django.core.validators import RegexValidator
from django.utils import timezone

# --- Existing User Model ---
class User(AbstractUser):
    ROLE_CHOICES = (
        ('user', 'Pet Owner'),
        ('owner', 'Shop Owner'),
        ('admin', 'Admin'),
    )

    username = models.CharField(
        max_length=150,
        unique=True,
        help_text="Required. Letters and digits only.",
        validators=[
            RegexValidator(
                regex=r"^[0-9a-zA-Z]+$",
                message="Username must be alphanumeric (letters and digits only).",
                code="invalid_username",
            )
        ],
        error_messages={
            "unique": "A user with that username already exists.",
        },
    )

    role = models.CharField(max_length=10, choices=ROLE_CHOICES, default='user')
    
    groups = models.ManyToManyField(
        Group,
        related_name='grooming_user_set',
        blank=True,
        help_text='The groups this user belongs to.',
        verbose_name='groups',
    )
    user_permissions = models.ManyToManyField(
        Permission,
        related_name='grooming_user_permissions_set',
        blank=True,
        help_text='Specific permissions for this user.',
        verbose_name='user permissions',
    )

# --- Original Grooming Models ---
class Shop(models.Model):
    owner = models.OneToOneField(User, on_delete=models.CASCADE, related_name='shop', null=True, blank=True)
    name = models.CharField(max_length=100)
    address = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    distance = models.CharField(max_length=50, help_text="Distance string for display")
    image_url = models.URLField(blank=True)
    rating = models.FloatField(default=5.0)
    reviews_count = models.IntegerField(default=0)
    image_color_class = models.CharField(max_length=50, default="text-blue-600")
    
    def __str__(self):
        return self.name

class PetType(models.Model):
    name = models.CharField(max_length=50) # Dog, Cat, Rabbit
    
    def __str__(self):
        return self.name

class Breed(models.Model):
    pet_type = models.ForeignKey(PetType, on_delete=models.CASCADE, related_name='breeds')
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name

class Service(models.Model):
    pet_type = models.ForeignKey(PetType, on_delete=models.CASCADE, related_name='services')
    name = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=6, decimal_places=2)

    def __str__(self):
        return f"{self.name} (₹{self.price})"

class Appointment(models.Model):
    STATUS_CHOICES = (
        ('Pending', 'Pending'),
        ('Confirmed', 'Confirmed'),
        ('Declined', 'Declined'),
        ('Rescheduled', 'Rescheduled'),
        ('Completed', 'Completed'),
    )

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='appointments')
    shop = models.ForeignKey(Shop, on_delete=models.CASCADE, related_name='appointments')
    owner_name = models.CharField(max_length=100)
    pet_name = models.CharField(max_length=100)
    pet_type = models.ForeignKey(PetType, on_delete=models.SET_NULL, null=True)
    breed = models.ForeignKey(Breed, on_delete=models.SET_NULL, null=True)
    services = models.ManyToManyField(Service)
    date = models.DateField()
    time = models.TimeField()
    notes = models.TextField(blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Pending')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.pet_name} @ {self.shop.name} ({self.status})"

# --- NEW: Vet & Disease Prediction Models ---

class Vet(models.Model):
    """Represents a veterinarian available for booking."""
    name = models.CharField(max_length=100)
    specialization = models.CharField(max_length=100, blank=True)
    contact_number = models.CharField(max_length=20, blank=True)

    def __str__(self):
        return f"Dr. {self.name}"

class DiseasePrediction(models.Model):
    """Stores the history of diseases predicted via the Health Check/Checkup page."""
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='disease_predictions')
    animal_type = models.CharField(max_length=50) # From checkup.html
    prediction = models.CharField(max_length=255) # The disease name
    confidence = models.FloatField(null=True, blank=True)
    image = models.ImageField(upload_to='predictions/', null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.prediction} for {self.animal_type} ({self.created_at.date()})"

class VetAppointment(models.Model):
    """Handles the specific vet booking form data."""
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='vet_appointments')
    vet = models.ForeignKey(Vet, on_delete=models.CASCADE, related_name='appointments')
    pet_type = models.ForeignKey(PetType, on_delete=models.SET_NULL, null=True, blank=True)
    breed = models.ForeignKey(Breed, on_delete=models.SET_NULL, null=True, blank=True)
    
    # Fields requested for the form
    user_name = models.CharField(max_length=100)
    pet_name = models.CharField(max_length=100)
    disease = models.CharField(max_length=255) # Selected from history
    date = models.DateField()
    time = models.TimeField()
    
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.pet_name} with {self.vet.name} on {self.date}"