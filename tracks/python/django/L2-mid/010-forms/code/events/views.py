from django.contrib import messages
from django.http import HttpRequest, HttpResponse
from django.shortcuts import get_object_or_404, redirect, render

from events.forms import EventForm
from events.models import Event


def event_list(request: HttpRequest) -> HttpResponse:
    return render(request, "events/list.html", {"events": Event.objects.order_by("starts_on")})


def edit_event(request: HttpRequest, event_id: int | None = None) -> HttpResponse:
    event = get_object_or_404(Event, pk=event_id) if event_id else None
    form = EventForm(request.POST or None, instance=event)
    if form.is_valid():
        form.save()
        messages.success(request, "Đã lưu sự kiện.")
        return redirect("event-list")
    return render(request, "events/form.html", {"form": form})
