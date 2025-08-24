from django import forms
from .models import Event, Registration

class EventForm(forms.ModelForm):
    class Meta:
        model = Event
        fields = ["title", "description", "date", "location", "banner"]

class RegistrationForm(forms.ModelForm):
    class Meta:
        model = Registration
        fields = ["payment_status"]
