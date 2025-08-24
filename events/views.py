from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from .models import Event, Registration


# List all events with optional location filter
class EventListView(ListView):
    model = Event
    template_name = "events/event_list.html"
    context_object_name = "events"
    paginate_by = 5

    def get_queryset(self):
        queryset = super().get_queryset().order_by("date")
        location = self.request.GET.get("location")
        if location:
            queryset = queryset.filter(location__icontains=location)
        return queryset


# Event details page
class EventDetailView(DetailView):
    model = Event
    template_name = "events/event_detail.html"


# Create a new event (only logged-in users)
class EventCreateView(LoginRequiredMixin, CreateView):
    model = Event
    fields = ["title", "description", "date", "location", "banner"]
    template_name = "events/event_form.html"
    success_url = reverse_lazy("event-list")

    def form_valid(self, form):
        form.instance.created_by = self.request.user
        return super().form_valid(form)


# Update an event (only the creator can edit)
class EventUpdateView(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
    model = Event
    fields = ["title", "description", "date", "location", "banner"]
    template_name = "events/event_form.html"
    success_url = reverse_lazy("event-list")

    def test_func(self):
        event = self.get_object()
        return self.request.user == event.created_by


# Delete an event (only the creator can delete)
class EventDeleteView(LoginRequiredMixin, UserPassesTestMixin, DeleteView):
    model = Event
    template_name = "events/event_confirm_delete.html"
    success_url = reverse_lazy("event-list")

    def test_func(self):
        event = self.get_object()
        return self.request.user == event.created_by


# Register for an event
@login_required
def register_event(request, pk):
    event = get_object_or_404(Event, pk=pk)
    Registration.objects.get_or_create(user=request.user, event=event)
    return redirect("event-detail", pk=pk)


# Unregister from an event
@login_required
def unregister_event(request, pk):
    event = get_object_or_404(Event, pk=pk)
    Registration.objects.filter(user=request.user, event=event).delete()
    return redirect("event-detail", pk=pk)
