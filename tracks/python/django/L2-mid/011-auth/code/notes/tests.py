from django.contrib.auth.models import Permission, User
from django.test import TestCase
from django.urls import reverse

from notes.models import Note

PASSWORD = "con-meo-an-ca-kho"


class AuthTest(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.lan, cls.minh = (User.objects.create_user(name, password=PASSWORD) for name in ("lan", "minh"))
        cls.note = Note.objects.create(owner=cls.lan, text="bí mật của Lan")

    def test_strangers_are_sent_to_login_and_back(self):
        response = self.client.get(reverse("note-list"))
        self.assertRedirects(response, "/login/?next=/")
        response = self.client.post("/login/?next=/", {"username": "lan", "password": PASSWORD})
        self.assertRedirects(response, "/")

    def test_login_never_redirects_to_another_site(self):
        response = self.client.post("/login/?next=https://evil.example", {"username": "lan", "password": PASSWORD})
        self.assertRedirects(response, "/")

    def test_people_see_only_their_notes(self):
        self.client.force_login(self.minh)
        self.assertNotContains(self.client.get("/"), "bí mật của Lan")

    def test_other_peoples_notes_look_missing(self):
        self.client.force_login(self.minh)
        self.assertEqual(self.client.post(reverse("note-delete", args=[self.note.pk])).status_code, 404)
        self.assertTrue(Note.objects.filter(pk=self.note.pk).exists())

    def test_owner_deletes_with_post_only(self):
        self.client.force_login(self.lan)
        url = reverse("note-delete", args=[self.note.pk])
        self.assertEqual(self.client.get(url).status_code, 405)
        self.assertRedirects(self.client.post(url), "/")
        self.assertFalse(Note.objects.exists())

    def test_publishing_needs_the_permission(self):
        url = reverse("note-publish", args=[self.note.pk])
        self.assertRedirects(self.client.post(url), f"/login/?next={url}")
        self.client.force_login(self.minh)
        self.assertEqual(self.client.post(url).status_code, 403)
        self.minh.user_permissions.add(Permission.objects.get(codename="publish_note"))
        self.assertRedirects(self.client.post(url), "/")
        self.note.refresh_from_db()
        self.assertTrue(self.note.is_public)

    def test_sign_up_refuses_short_passwords(self):
        for password, count in (("ngan", 0), (PASSWORD, 1)):
            self.client.post("/sign-up/", {"username": "hoa", "password1": password, "password2": password})
            self.assertEqual(User.objects.filter(username="hoa").count(), count)
