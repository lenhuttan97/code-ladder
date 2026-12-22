from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from recipes.models import Recipe


class RecipeViewsTest(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.lan, cls.minh = (User.objects.create_user(name) for name in ("lan", "minh"))
        for title, minutes in (("Phở", 180), ("Bún", 60), ("Cơm", 30)):
            Recipe.objects.create(author=cls.lan, title=title, minutes=minutes)
        cls.pho = Recipe.objects.get(title="Phở")

    def titles(self, url):
        return [recipe.title for recipe in self.client.get(url).context["recipe_list"]]

    def test_list_pages_and_filter(self):
        self.assertEqual(self.titles("/"), ["Bún", "Cơm"])
        self.assertEqual(self.titles("/?page=2"), ["Phở"])
        self.assertEqual(self.titles("/?max=60"), ["Bún", "Cơm"])
        self.assertEqual(self.titles("/?max=abc"), ["Bún", "Cơm"])
        self.assertContains(self.client.get("/?max=200"), "max=200&amp;page=2")

    def test_list_uses_a_fixed_number_of_queries(self):
        with self.assertNumQueries(2):
            self.client.get("/")

    def test_author_is_the_signed_in_user(self):
        self.client.force_login(self.minh)
        response = self.client.post("/new/", {"title": "Chè", "minutes": 20, "author": self.lan.pk}, follow=True)
        self.assertEqual(Recipe.objects.get(title="Chè").author, self.minh)
        self.assertContains(response, "Đã lưu Chè.")

    def test_strangers_and_other_users_cannot_change_a_recipe(self):
        for name in ("recipe-update", "recipe-delete"):
            url = reverse(name, args=[self.pho.pk])
            self.client.logout()
            self.assertRedirects(self.client.post(url), f"/login/?next={url}", fetch_redirect_response=False)
            self.client.force_login(self.minh)
            self.assertEqual(self.client.post(url, {"title": "x", "minutes": 1}).status_code, 404)
        self.pho.refresh_from_db()
        self.assertEqual(self.pho.title, "Phở")

    def test_owner_updates_and_deletes(self):
        self.client.force_login(self.lan)
        response = self.client.post(f"/{self.pho.pk}/edit/", {"title": "Phở bò", "minutes": 200})
        self.assertRedirects(response, self.pho.get_absolute_url())
        self.assertRedirects(self.client.post(f"/{self.pho.pk}/delete/"), "/")
        self.assertFalse(Recipe.objects.filter(pk=self.pho.pk).exists())
