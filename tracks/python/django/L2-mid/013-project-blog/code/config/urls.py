from django.contrib.auth import views as auth_views
from django.urls import path

from blog import views

urlpatterns = [
    path("", views.PostList.as_view(), name="post-list"),
    path("posts/new/", views.PostCreate.as_view(), name="post-create"),
    path("posts/<int:pk>/", views.PostDetail.as_view(), name="post-detail"),
    path("posts/<int:pk>/edit/", views.PostUpdate.as_view(), name="post-update"),
    path("posts/<int:pk>/comments/", views.add_comment, name="comment-create"),
    path("login/", auth_views.LoginView.as_view(), name="login"),
    path("logout/", auth_views.LogoutView.as_view(), name="logout"),
]
