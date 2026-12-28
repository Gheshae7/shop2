from django.db.models.signals import post_delete
from django.dispatch import receiver

from .models import SiteSettings, HeroSection, SpecialOffer
from basic.file_utils import delete_instance_files


@receiver(post_delete, sender=SiteSettings)
def delete_site_settings_files(sender, instance, **kwargs):
    delete_instance_files(instance)


@receiver(post_delete, sender=HeroSection)
def delete_hero_section_files(sender, instance, **kwargs):
    delete_instance_files(instance)


@receiver(post_delete, sender=SpecialOffer)
def delete_special_offer_files(sender, instance, **kwargs):
    delete_instance_files(instance)