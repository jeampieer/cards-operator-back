# python
from datetime import datetime

# django
from django.contrib.auth.hashers import make_password, check_password
from django.db.models.signals import pre_save, post_save
from django.dispatch import receiver

# local
from .models import User


@receiver(pre_save, sender=User)
def hash_password(sender, instance, **kwargs):
    # Aplicar solo para usuarios que no sean superusuarios ni staffs
    if not instance.is_superuser and not instance.is_staff:
        # Si se ha enviado un campo password, hashearla al crear o editar
        if instance.pk is None or instance.password != User.objects.get(pk=instance.pk).password:
            instance.password = make_password(instance.password)
