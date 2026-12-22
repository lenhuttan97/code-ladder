from django.db.models import Q, QuerySet
from django.shortcuts import get_object_or_404
from django.utils import timezone
from rest_framework import mixins, serializers, viewsets
from rest_framework.authtoken.views import ObtainAuthToken
from rest_framework.decorators import action
from rest_framework.permissions import SAFE_METHODS, BasePermission, IsAuthenticatedOrReadOnly
from rest_framework.request import Request
from rest_framework.response import Response
from rest_framework.throttling import ScopedRateThrottle

from blog.models import Comment, Post


class IsAuthorOrReadOnly(BasePermission):
    message = "Chỉ tác giả được thay đổi bài viết."

    def has_object_permission(self, request: Request, view, post: Post) -> bool:
        return request.method in SAFE_METHODS or post.author_id == request.user.pk


class PostSerializer(serializers.ModelSerializer):
    author = serializers.CharField(source="author.username", read_only=True)
    comment_count = serializers.IntegerField(read_only=True, default=0)

    class Meta:
        model = Post
        fields = ["id", "title", "body", "author", "published_at", "comment_count"]
        read_only_fields = ["published_at"]


class PostSummarySerializer(PostSerializer):
    class Meta(PostSerializer.Meta):
        fields = ["id", "title", "author", "published_at", "comment_count"]


class CommentSerializer(serializers.ModelSerializer):
    author = serializers.CharField(source="author.username", read_only=True)

    class Meta:
        model = Comment
        fields = ["id", "author", "text", "created_at"]


class PostViewSet(viewsets.ModelViewSet):
    permission_classes = [IsAuthenticatedOrReadOnly, IsAuthorOrReadOnly]

    def get_queryset(self) -> QuerySet[Post]:
        return Post.objects.visible_to(self.request.user).for_api()

    def get_serializer_class(self):
        return PostSummarySerializer if self.action == "list" else PostSerializer

    def perform_create(self, serializer: PostSerializer) -> None:
        serializer.save(author=self.request.user)

    @action(detail=True, methods=["post"])
    def publish(self, request: Request, pk: str) -> Response:
        post = self.get_object()
        if post.published_at is None:
            post.published_at = timezone.now()
            post.save(update_fields=["published_at"])
        return Response(self.get_serializer(post).data)


class CommentViewSet(
    mixins.ListModelMixin, mixins.CreateModelMixin, mixins.DestroyModelMixin, viewsets.GenericViewSet
):
    serializer_class = CommentSerializer
    throttle_scope = "comment"

    def get_throttles(self):
        return [ScopedRateThrottle()] if self.action == "create" else []

    def get_queryset(self) -> QuerySet[Comment]:
        comments = Comment.objects.filter(post=self._post()).select_related("author").order_by("created_at", "pk")
        if self.action == "destroy":
            user = self.request.user
            return comments.filter(Q(author=user) | Q(post__author=user))
        return comments

    def perform_create(self, serializer: CommentSerializer) -> None:
        serializer.save(post=self._post(), author=self.request.user)

    def _post(self) -> Post:
        return get_object_or_404(Post.objects.visible_to(self.request.user), pk=self.kwargs["post_pk"])


class LoginView(ObtainAuthToken):
    throttle_classes = [ScopedRateThrottle]
    throttle_scope = "login"
