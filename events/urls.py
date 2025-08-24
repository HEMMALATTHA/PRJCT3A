from django.urls import path
from .views import (
    EventListView, EventDetailView, EventCreateView,
    EventUpdateView, EventDeleteView, register_event, unregister_event
)

urlpatterns = [
    path("", EventListView.as_view(), name="event-list"),
    path("event/<int:pk>/", EventDetailView.as_view(), name="event-detail"),
    path("event/new/", EventCreateView.as_view(), name="event-create"),
    path("event/<int:pk>/edit/", EventUpdateView.as_view(), name="event-update"),
    path("event/<int:pk>/delete/", EventDeleteView.as_view(), name="event-delete"),
    path("event/<int:pk>/register/", register_event, name="event-register"),
    path("event/<int:pk>/unregister/", unregister_event, name="event-unregister"),
]
