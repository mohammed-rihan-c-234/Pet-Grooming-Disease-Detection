from django.core.management.base import BaseCommand
from grooming.models import User, Shop, PetType, Breed, Service, Appointment
import datetime
from django.utils import timezone

class Command(BaseCommand):
    help = 'Populate database with initial mock data'

    def handle(self, *args, **kwargs):
        self.stdout.write('Seeding data...')

        # 1. Create Users
        # Admin
        if not User.objects.filter(username='admin').exists():
            User.objects.create_superuser('admin', 'admin@example.com', 'admin', role='admin')
            self.stdout.write('Created Admin (admin/admin)')
        
        # Regular User
        alice, created = User.objects.get_or_create(
            username='user', 
            defaults={'email': 'alice@example.com', 'role': 'user', 'first_name': 'Alice', 'last_name': 'Walker'}
        )
        if created:
            alice.set_password('1234')
            alice.save()
            self.stdout.write('Created User (user/1234)')

        # Shop Owners
        bob, created = User.objects.get_or_create(
            username='owner', 
            defaults={'email': 'bob@example.com', 'role': 'owner', 'first_name': 'Bob', 'last_name': 'Groomer'}
        )
        if created:
            bob.set_password('1234')
            bob.save()

        sarah, created = User.objects.get_or_create(
            username='owner2', 
            defaults={'email': 'sarah@example.com', 'role': 'owner', 'first_name': 'Sarah', 'last_name': 'Snips'}
        )
        if created:
            sarah.set_password('1234')
            sarah.save()
        
        mike, created = User.objects.get_or_create(
            username='owner3', 
            defaults={'email': 'mike@example.com', 'role': 'owner', 'first_name': 'Mike', 'last_name': 'Mutt'}
        )
        if created:
            mike.set_password('1234')
            mike.save()
        
        self.stdout.write('Created Shop Owners (owner, owner2, owner3 / 1234)')

        # 2. Create Shops
        Shop.objects.get_or_create(
            owner=bob,
            defaults={
                'name': "Paws & Relax Spa",
                'address': "123 Bark Avenue",
                'description': "Luxury spa treatments for your furry friends.",
                'distance': "0.8 miles",
                'rating': 4.8,
                'reviews_count': 124,
                'image_color_class': "bg-blue-100 text-blue-600"
            }
        )
        
        Shop.objects.get_or_create(
            owner=sarah,
            defaults={
                'name': "The Grooming Room",
                'address': "456 Whisker Lane",
                'description': "Quick, affordable, and friendly service.",
                'distance': "1.2 miles",
                'rating': 4.5,
                'reviews_count': 89,
                'image_color_class': "bg-purple-100 text-purple-600"
            }
        )
        
        Shop.objects.get_or_create(
            owner=mike,
            defaults={
                'name': "Fancy Fur Studio",
                'address': "789 Bone Blvd",
                'description': "Award-winning styles for show dogs.",
                'distance': "2.5 miles",
                'rating': 4.9,
                'reviews_count': 210,
                'image_color_class': "bg-pink-100 text-pink-600"
            }
        )
        self.stdout.write('Created Shops')

        # 3. Pet Data (Types, Breeds, Services)
        pet_data = {
            "Dog": {
                "breeds": ["Golden Retriever", "Labrador", "Poodle", "Bulldog", "German Shepherd", "Beagle", "Mixed"],
                "services": [("Bath & Brush", 40), ("Full Haircut", 65), ("Nail Trim", 15), ("Teeth Cleaning", 20)]
            },
            "Cat": {
                "breeds": ["Persian", "Siamese", "Maine Coon", "Ragdoll", "Bengal", "Domestic Short Hair"],
                "services": [("Waterless Bath", 35), ("De-shedding Treatment", 50), ("Claw Trimming", 15), ("Lion Cut", 70)]
            },
            "Rabbit": {
                "breeds": ["Holland Lop", "Lionhead", "Netherland Dwarf", "Flemish Giant"],
                "services": [("Full Groom", 45), ("Nail Trim", 12), ("Mat Removal", 30)]
            }
        }

        for p_name, data in pet_data.items():
            p_type, _ = PetType.objects.get_or_create(name=p_name)
            
            for breed in data['breeds']:
                Breed.objects.get_or_create(pet_type=p_type, name=breed)
            
            for svc_name, price in data['services']:
                Service.objects.get_or_create(pet_type=p_type, name=svc_name, defaults={'price': price})
        
        self.stdout.write('Created Pet Types, Breeds, and Services')

        # 4. Create Sample Appointments (if none exist)
        if not Appointment.objects.exists():
            # Retrieve necessary objects
            try:
                shop2 = Shop.objects.get(owner__username='owner2')
                shop3 = Shop.objects.get(owner__username='owner3')
                cat_type = PetType.objects.get(name="Cat")
                siamese = Breed.objects.get(name="Siamese", pet_type=cat_type)
                bath_svc = Service.objects.get(name="Waterless Bath", pet_type=cat_type)

                dog_type = PetType.objects.get(name="Dog")
                golden = Breed.objects.get(name="Golden Retriever", pet_type=dog_type)
                cut_svc = Service.objects.get(name="Full Haircut", pet_type=dog_type)

                # Apt 1 for Sarah (Shop 2)
                apt1 = Appointment.objects.create(
                    user=alice,
                    shop=shop2,
                    owner_name="Alice Walker",
                    pet_name="Mittens",
                    pet_type=cat_type,
                    breed=siamese,
                    date=datetime.date.today() + datetime.timedelta(days=1),
                    time=datetime.time(14, 0),
                    status="Pending"
                )
                apt1.services.add(bath_svc)

                # Apt 2 for Mike (Shop 3)
                apt2 = Appointment.objects.create(
                    user=alice,
                    shop=shop3,
                    owner_name="Alice Walker",
                    pet_name="Rover",
                    pet_type=dog_type,
                    breed=golden,
                    date=datetime.date.today() + datetime.timedelta(days=2),
                    time=datetime.time(9, 30),
                    status="Pending"
                )
                apt2.services.add(cut_svc)
                self.stdout.write('Created Sample Appointments')
                
            except Exception as e:
                self.stdout.write(self.style.WARNING(f'Could not create appointments (might be missing data): {e}'))

        self.stdout.write(self.style.SUCCESS('Successfully seeded database'))
