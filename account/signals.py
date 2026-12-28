from django.db import transaction
from django.db.models.signals import post_delete
from django.dispatch import receiver
from .models import User
from basic.file_utils import delete_instance_files


@receiver(post_delete, sender=User)
def delete_user_files(sender, instance, **kwargs):
    delete_instance_files(instance)