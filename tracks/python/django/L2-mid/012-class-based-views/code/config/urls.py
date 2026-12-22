from django.urls import path

from recipes import views

urlpatterns = [
    path("", views.RecipeList.as_view(), name="recipe-list"),
    path("new/", views.RecipeCreate.as_view(), name="recipe-create"),
    path("<int:pk>/", views.RecipeDetail.as_view(), name="recipe-detail"),
    path("<int:pk>/edit/", views.RecipeUpdate.as_view(), name="recipe-update"),
    path("<int:pk>/delete/", views.RecipeDelete.as_view(), name="recipe-delete"),
]
