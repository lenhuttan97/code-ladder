from datetime import timedelta

from django.contrib.auth.models import User
from django.core.cache import cache
from django.utils import timezone
from rest_framework.test import APITestCase

from blog.models import Comment, Post


class BlogApiTest(APITestCase):
    @classmethod
    def setUpTestData(cls):
        cls.lan, cls.minh, cls.hoa = (User.objects.create_user(name) for name in ("lan", "minh", "hoa"))
        yesterday = timezone.now() - timedelta(days=1)
        cls.post = Post.objects.create(author=cls.lan, title="Đã đăng", body="...", published_at=yesterday)
        cls.draft = Post.objects.create(author=cls.lan, title="Nháp", body="...")
        cls.comments = f"/api/posts/{cls.post.pk}/comments/"

    def setUp(self):
        cache.clear()

    def each_role(self, method, url, data=None):
        for user in (None, self.minh, self.lan):
            self.client.force_authenticate(user)
            yield getattr(self.client, method)(url, data).status_code

    def test_roles_on_posts(self):
        published, draft = (f"/api/posts/{post.pk}/" for post in (self.post, self.draft))
        self.assertEqual(list(self.each_role("get", published)), [200, 200, 200])
        self.assertEqual(list(self.each_role("get", draft)), [404, 404, 200])
        self.assertEqual(list(self.each_role("patch", published, {"title": "x"})), [401, 403, 200])
        self.assertEqual(list(self.each_role("post", "/api/posts/", {"title": "a", "body": "b"})), [401, 201, 201])
        self.assertEqual(list(self.each_role("post", f"{draft}comments/", {"text": "a"})), [401, 404, 201])

    def test_publish_is_repeatable_and_only_way_to_set_the_date(self):
        self.client.force_authenticate(self.lan)
        url = f"/api/posts/{self.draft.pk}/"
        self.assertIsNone(self.client.patch(url, {"published_at": "2020-01-01T00:00:00Z"}).json()["published_at"])
        first = self.client.post(f"{url}publish/").json()["published_at"]
        self.assertIsNotNone(first)
        self.assertEqual(self.client.post(f"{url}publish/").json()["published_at"], first)

    def test_list_is_light_paged_and_has_fixed_queries(self):
        for n in range(12):
            post = Post.objects.create(author=self.lan, title=f"T{n}", body="dài", published_at=self.post.published_at)
            Comment.objects.create(post=post, author=self.minh, text="hay")
        with self.assertNumQueries(2):
            data = self.client.get("/api/posts/").json()
        self.assertEqual((data["count"], len(data["results"])), (13, 10))
        self.assertNotIn("body", data["results"][0])
        self.assertEqual(data["results"][0]["comment_count"], 1)
        self.assertEqual(len(self.client.get("/api/posts/?page_size=1000").json()["results"]), 13)

    def test_who_deletes_a_comment(self):
        for user, status in ((self.hoa, 404), (self.minh, 204), (self.lan, 204)):
            comment = Comment.objects.create(post=self.post, author=self.minh, text="hay")
            self.client.force_authenticate(user)
            self.assertEqual(self.client.delete(f"{self.comments}{comment.pk}/").status_code, status)

    def test_comment_belongs_to_the_post_in_the_url(self):
        other = Post.objects.create(author=self.minh, title="Khác", body="", published_at=self.post.published_at)
        comment = Comment.objects.create(post=other, author=self.minh, text="hay")
        self.client.force_authenticate(self.minh)
        self.assertEqual(self.client.delete(f"{self.comments}{comment.pk}/").status_code, 404)

    def test_comment_flood_is_limited(self):
        self.client.force_authenticate(self.minh)
        codes = [self.client.post(self.comments, {"text": "spam"}).status_code for _ in range(11)]
        self.assertEqual(codes, [201] * 10 + [429])
        self.assertEqual(self.client.get(self.comments).status_code, 200)
