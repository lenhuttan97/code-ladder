from django.urls import include, path
from rest_framework.routers import DefaultRouter

from tasks import api

router = DefaultRouter()
router.register("projects", api.ProjectViewSet, basename="project")
router.register("tasks", api.TaskViewSet, basename="task")

urlpatterns = [path("api/login/", api.LoginView.as_view(), name="api-login"), path("api/", include(router.urls))]
