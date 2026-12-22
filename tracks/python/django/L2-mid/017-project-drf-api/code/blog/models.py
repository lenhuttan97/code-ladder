from django.conf import settings
from django.db import models
from django.db.models import Count, Q
from django.utils import timezone


class PostQuerySet(models.QuerySet):
    def visible_to(self, user) -> "PostQuerySet":
        published = Q(published_at__lte=timezone.now())
        return self.filter(published | Q(author=user)) if user.is_authenticated else self.filter(published)

    def for_api(self) -> "PostQuerySet":
        return self.select_related("author").annotate(comment_count=Count("comments")).order_by("-published_at", "-pk")


class Post(models.Model):
    author = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT, related_name="posts")
    title = models.CharField(max_length=120)
    body = models.TextField()
    published_at = models.DateTimeField(null=True, blank=True, db_index=True)

    objects = PostQuerySet.as_manager()


class Comment(models.Model):
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name="comments")
    author = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="comments")
    text = models.CharField(max_length=1000)
    created_at = models.DateTimeField(auto_now_add=True)
