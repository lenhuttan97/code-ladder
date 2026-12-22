from datetime import timedelta

from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse
from django.utils import timezone

from blog.models import Comment, Post


class BlogTest(TestCase):
    @classmethod
    def setUpTestData(cls):
        now = timezone.now()
        cls.lan, cls.minh = (User.objects.create_user(name) for name in ("lan", "minh"))
        cls.old, cls.new, cls.future, cls.draft = (
            Post.objects.create(author=cls.lan, title=title, body="...", published_at=when)
            for title, when in (
                ("Cũ", now - timedelta(days=2)), ("Mới", now - timedelta(days=1)),
                ("Hẹn giờ", now + timedelta(days=1)), ("Nháp", None),
            )
        )

    def test_list_shows_published_posts_newest_first(self):
        self.assertEqual([p.title for p in self.client.get("/").context["post_list"]], ["Mới", "Cũ"])

    def test_hidden_posts_are_missing_for_everyone_but_the_author(self):
        for post in (self.future, self.draft):
            self.assertEqual(self.client.get(post.get_absolute_url()).status_code, 404)
            self.client.force_login(self.minh)
            self.assertEqual(self.client.get(post.get_absolute_url()).status_code, 404)
            self.client.force_login(self.lan)
            self.assertContains(self.client.get(post.get_absolute_url()), "(bản nháp)")
            self.client.logout()

    def test_queries_do_not_grow_with_comments(self):
        for n in range(8):
            Comment.objects.create(post=self.old, author=User.objects.create_user(f"u{n}"), text="hay")
        with self.assertNumQueries(2):
            self.assertContains(self.client.get("/"), "8 bình luận")
        with self.assertNumQueries(2):
            self.client.get(self.old.get_absolute_url())

    def test_comment_needs_login_and_a_published_post(self):
        url = reverse("comment-create", args=[self.old.pk])
        self.assertRedirects(self.client.post(url, {"text": "hay"}), f"/login/?next={url}")
        self.client.force_login(self.minh)
        self.assertEqual(self.client.post(reverse("comment-create", args=[self.draft.pk]), {"text": "x"}).status_code, 404)
        self.assertEqual(self.client.post(url, {"text": " "}).status_code, 422)
        self.assertRedirects(self.client.post(url, {"text": "<script>alert(1)</script>"}), self.old.get_absolute_url())
        self.assertContains(self.client.get(self.old.get_absolute_url()), "minh: &lt;script&gt;")
        self.assertEqual(Comment.objects.count(), 1)

    def test_only_the_author_edits(self):
        url = reverse("post-update", args=[self.old.pk])
        self.client.force_login(self.minh)
        self.assertEqual(self.client.post(url, {"title": "x", "body": "x"}).status_code, 404)
        self.client.force_login(self.lan)
        self.client.post(url, {"title": "Đã sửa", "body": "...", "published_at": ""})
        self.old.refresh_from_db()
        self.assertEqual((self.old.title, self.old.published_at), ("Đã sửa", None))

    def test_pages(self):
        for n in range(5):
            Post.objects.create(author=self.lan, title=f"T{n}", body="x", published_at=self.new.published_at)
        pages = [self.client.get(f"/?page={page}") for page in (1, 2)]
        titles = [post.title for page in pages for post in page.context["post_list"]]
        self.assertEqual((len(titles), len(set(titles))), (7, 7))
        self.assertContains(pages[0], "Trang 1 / 2")
        self.assertEqual(self.client.get("/?page=99").status_code, 404)
