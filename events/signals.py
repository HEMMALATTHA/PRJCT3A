from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import Registration
from django.core.mail import send_mail

@receiver(post_save, sender=Registration)
def send_welcome_email(sender, instance, created, **kwargs):
    if created:
        send_mail(
            "Welcome to the Event",
            f"Hi {instance.user.username}, thanks for registering for {instance.event.title}!",
            "noreply@event.com",
            [instance.user.email],
        )
