from django.contrib.auth.decorators import login_required, permission_required
from django.contrib.auth.forms import UserCreationForm
from django.http import HttpRequest, HttpResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from notes.models import Note


@login_required
def note_list(request: HttpRequest) -> HttpResponse:
    return render(request, "notes/list.html", {"notes": request.user.notes.order_by("-pk")})


@login_required
@require_POST
def delete_note(request: HttpRequest, note_id: int) -> HttpResponse:
    get_object_or_404(Note, pk=note_id, owner=request.user).delete()
    return redirect("note-list")


@login_required
@permission_required("notes.publish_note", raise_exception=True)
@require_POST
def publish_note(request: HttpRequest, note_id: int) -> HttpResponse:
    note = get_object_or_404(Note, pk=note_id)
    note.is_public = True
    note.save(update_fields=["is_public"])
    return redirect("note-list")


def sign_up(request: HttpRequest) -> HttpResponse:
    form = UserCreationForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect("login")
    return render(request, "registration/sign_up.html", {"form": form})
