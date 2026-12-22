from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.messages.views import SuccessMessageMixin
from django.db.models import QuerySet
from django.forms import ModelForm
from django.http import HttpResponse
from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, DetailView, ListView, UpdateView

from recipes.models import Recipe


class RecipeList(ListView):
    model = Recipe
    paginate_by = 2

    def get_queryset(self) -> QuerySet[Recipe]:
        recipes = super().get_queryset().select_related("author").order_by("title", "pk")
        minutes = self.request.GET.get("max", "")
        return recipes.filter(minutes__lte=int(minutes)) if minutes.isdecimal() else recipes


class RecipeDetail(DetailView):
    model = Recipe


class OwnRecipesMixin(LoginRequiredMixin):
    """Limit a view to the recipes of the signed-in user; others get 404."""

    def get_queryset(self) -> QuerySet[Recipe]:
        return super().get_queryset().filter(author=self.request.user)


class RecipeCreate(LoginRequiredMixin, SuccessMessageMixin, CreateView):
    model = Recipe
    fields = ["title", "minutes"]
    success_message = "Đã lưu %(title)s."

    def form_valid(self, form: ModelForm) -> HttpResponse:
        form.instance.author = self.request.user
        return super().form_valid(form)


class RecipeUpdate(OwnRecipesMixin, UpdateView):
    model = Recipe
    fields = ["title", "minutes"]


class RecipeDelete(OwnRecipesMixin, DeleteView):
    model = Recipe
    success_url = reverse_lazy("recipe-list")
