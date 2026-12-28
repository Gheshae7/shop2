from django.db import transaction
from django.db.models.signals import post_delete
from django.dispatch import receiver
from .models import Category, ProductsImages
from basic.file_utils import delete_instance_files


# region Category

@receiver(post_delete, sender=Category)
def delete_category_files(sender, instance, **kwargs):
    delete_instance_files(instance)


# endregion Category


# region ProductsImages

@receiver(post_delete, sender=ProductsImages)
def delete_product_images_files(sender, instance, **kwargs):
    delete_instance_files(instance)


# endregion ProductsImages