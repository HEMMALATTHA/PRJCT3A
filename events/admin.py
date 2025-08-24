from django.contrib import admin

from .models import Event, Registration

@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    list_display = ("title", "date", "location", "created_by")
    search_fields = ("title", "location")
    list_filter = ("date", "location")


@admin.register(Registration)
class RegistrationAdmin(admin.ModelAdmin):
    list_display = ("user", "event", "payment_status")
    search_fields = ("user__username", "event__title")
    list_filter = ("payment_status", "event")