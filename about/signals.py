from django.db.models.signals import post_delete
from django.dispatch import receiver
from .models import TeamMember
from basic.file_utils import delete_instance_files


@receiver(post_delete, sender=TeamMember)
def delete_team_member_files(sender, instance, **kwargs):
    delete_instance_files(instance)