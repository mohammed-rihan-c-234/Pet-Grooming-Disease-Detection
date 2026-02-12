from django.db.models.signals import pre_delete
from django.dispatch import receiver
from django.contrib.auth.models import Group, Permission

from .models import Appointment, Service, User


@receiver(pre_delete, sender=User)
def user_pre_delete_clear_m2m(sender, instance: User, using, **kwargs):
    instance.groups.through.objects.using(using).filter(user=instance).delete()
    instance.user_permissions.through.objects.using(using).filter(user=instance).delete()


@receiver(pre_delete, sender=Appointment)
def appointment_pre_delete_clear_services(sender, instance: Appointment, using, **kwargs):
    instance.services.through.objects.using(using).filter(appointment=instance).delete()


@receiver(pre_delete, sender=Service)
def service_pre_delete_clear_appointments(sender, instance: Service, using, **kwargs):
    Appointment.services.through.objects.using(using).filter(service=instance).delete()


@receiver(pre_delete, sender=Group)
def group_pre_delete_clear_users(sender, instance: Group, using, **kwargs):
    User.groups.through.objects.using(using).filter(group=instance).delete()


@receiver(pre_delete, sender=Permission)
def permission_pre_delete_clear_users(sender, instance: Permission, using, **kwargs):
    User.user_permissions.through.objects.using(using).filter(permission=instance).delete()
