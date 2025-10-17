from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import Language, PageModels

@receiver(post_save, sender=Language)
def update_pages_on_language_change(sender, instance, **kwargs):
    pages = PageModels.objects.filter(lang=instance)
    for p in pages:
        p.save()  # avtomatik updated_ed yangilanadi

 # signalni ro'yxatdan o'tkazish