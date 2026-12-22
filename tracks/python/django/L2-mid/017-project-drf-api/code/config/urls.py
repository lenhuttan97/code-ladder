from django.urls import include, path
from rest_framework.routers import DefaultRouter

from blog import api

router = DefaultRouter()
router.register("posts", api.PostViewSet, basename="post")
router.register(r"posts/(?P<post_pk>\d+)/comments", api.CommentViewSet, basename="comment")

urlpatterns = [path("api/login/", api.LoginView.as_view()), path("api/", include(router.urls))]
