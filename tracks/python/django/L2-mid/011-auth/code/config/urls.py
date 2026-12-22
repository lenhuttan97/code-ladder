from django.contrib.auth import views as auth_views
from django.urls import path

from notes import views

urlpatterns = [
    path("login/", auth_views.LoginView.as_view(), name="login"),
    path("logout/", auth_views.LogoutView.as_view(), name="logout"),
    path("sign-up/", views.sign_up, name="sign-up"),
    path("", views.note_list, name="note-list"),
    path("notes/<int:note_id>/delete/", views.delete_note, name="note-delete"),
    path("notes/<int:note_id>/publish/", views.publish_note, name="note-publish"),
]
