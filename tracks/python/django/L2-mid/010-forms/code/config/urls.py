from django.urls import path

from events import views

urlpatterns = [
    path("", views.event_list, name="event-list"),
    path("new/", views.edit_event, name="event-create"),
    path("<int:event_id>/edit/", views.edit_event, name="event-edit"),
]
