from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User, Shop, Appointment, PetType, Breed, Service

# 1. Custom User Admin
# We need to extend the default UserAdmin to show our custom 'role' field
class CustomUserAdmin(UserAdmin):
    model = User
    
    # Fields to display in the list view (columns)
    list_display = ['username', 'email', 'first_name', 'last_name', 'role', 'is_staff']
    
    # Filter options on the right sidebar
    list_filter = ['role', 'is_staff', 'is_superuser']
    
    # Fields to show when editing a user
    fieldsets = UserAdmin.fieldsets + (
        ('Custom Fields', {'fields': ('role',)}),
    )
    
    # Fields to show when creating a new user
    add_fieldsets = UserAdmin.add_fieldsets + (
        ('Custom Fields', {'fields': ('role',)}),
    )

# 2. Shop Admin
class ShopAdmin(admin.ModelAdmin):
    list_display = ['name', 'owner', 'rating', 'reviews_count', 'image_url']
    search_fields = ['name', 'address']
    fields = ['owner', 'name', 'address', 'description', 'distance', 'image_url', 'rating', 'reviews_count']

# 3. Appointment Admin
class AppointmentAdmin(admin.ModelAdmin):
    list_display = ['pet_name', 'shop', 'owner_name', 'date', 'time', 'status']
    list_filter = ['status', 'date', 'shop']
    search_fields = ['owner_name', 'pet_name']

# 4. Register everything
admin.site.register(User, CustomUserAdmin)
admin.site.register(Shop, ShopAdmin)
admin.site.register(Appointment, AppointmentAdmin)
admin.site.register(PetType)
admin.site.register(Breed)
admin.site.register(Service)
