from django.db.models import Q, QuerySet
from rest_framework import serializers, viewsets
from rest_framework.authtoken.views import ObtainAuthToken
from rest_framework.permissions import IsAuthenticated
from rest_framework.throttling import ScopedRateThrottle

from tasks.models import Project, Task
from tasks.permissions import IsOwnerOrReadOnly, OnlyOwnerDeletes


def projects_of(user) -> QuerySet[Project]:
    return Project.objects.filter(Q(owner=user) | Q(members=user)).distinct()


class ProjectSerializer(serializers.ModelSerializer):
    class Meta:
        model = Project
        fields = ["id", "name"]


class TaskSerializer(serializers.ModelSerializer):
    class Meta:
        model = Task
        fields = ["id", "project", "title", "is_done"]

    def validate_project(self, project: Project) -> Project:
        if not projects_of(self.context["request"].user).filter(pk=project.pk).exists():
            raise serializers.ValidationError("Không có dự án này.", code="does_not_exist")
        return project


class ProjectViewSet(viewsets.ModelViewSet):
    serializer_class = ProjectSerializer
    permission_classes = [IsAuthenticated, IsOwnerOrReadOnly]

    def get_queryset(self) -> QuerySet[Project]:
        return projects_of(self.request.user).order_by("name", "pk")

    def perform_create(self, serializer: ProjectSerializer) -> None:
        serializer.save(owner=self.request.user)


class TaskViewSet(viewsets.ModelViewSet):
    serializer_class = TaskSerializer
    permission_classes = [IsAuthenticated, OnlyOwnerDeletes]

    def get_queryset(self) -> QuerySet[Task]:
        return Task.objects.filter(project__in=projects_of(self.request.user)).select_related("project").order_by("pk")


class LoginView(ObtainAuthToken):
    throttle_classes = [ScopedRateThrottle]
    throttle_scope = "login"
