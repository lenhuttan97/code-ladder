from rest_framework.permissions import SAFE_METHODS, BasePermission
from rest_framework.request import Request
from rest_framework.views import APIView

from tasks.models import Project, Task


class IsOwnerOrReadOnly(BasePermission):
    message = "Chỉ chủ dự án được thay đổi."

    def has_object_permission(self, request: Request, view: APIView, project: Project) -> bool:
        return request.method in SAFE_METHODS or project.owner_id == request.user.pk


class OnlyOwnerDeletes(BasePermission):
    def has_object_permission(self, request: Request, view: APIView, task: Task) -> bool:
        return request.method != "DELETE" or task.project.owner_id == request.user.pk
