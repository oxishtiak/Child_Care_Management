# childcare/signals.py
from django.dispatch import receiver
from allauth.account.signals import user_logged_in, user_signed_up
from .models import Parent


# Google first-time signup
@receiver(user_signed_up)
def create_parent_on_signup(sender, request, user, **kwargs):
    Parent.objects.get_or_create(user=user, defaults={"phone": ""})


# Google login (not first time)
@receiver(user_logged_in)
def ensure_parent_on_login(sender, request, user, **kwargs):
    Parent.objects.get_or_create(user=user, defaults={"phone": ""})
