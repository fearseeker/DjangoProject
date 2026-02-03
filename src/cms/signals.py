from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import Cinema, Hall, SEO


@receiver(post_save, sender=Cinema)
def create_first_hall(sender, instance, created, **kwargs):

    if not created:
        return

    seo = SEO.objects.create(
        title=f"Зал 1",
        url=f"aaa",
        description=f"Зал 1 кинотеатра",
    )

    Hall.objects.get_or_create(
        cinema=instance,
        defaults={'name': 'Зал 1', 'description': 'Автоматически созданный зал', 'seo': seo, 'is_default': True,}
    )