from django.test import Client, TestCase
from django.urls import reverse

from events.models import Event

GOOD = {"name": "Hội sách", "starts_on": "2026-03-10", "ends_on": "2026-03-12", "seats": 50}


class EventFormTest(TestCase):
    def test_create_redirects_and_shows_a_message(self):
        response = self.client.post(reverse("event-create"), GOOD, follow=True)
        self.assertRedirects(response, reverse("event-list"))
        self.assertContains(response, "Đã lưu sự kiện.")
        self.assertContains(response, "Hội sách (10/03/2026)")

    def test_errors_keep_what_the_user_typed(self):
        response = self.client.post(reverse("event-create"), GOOD | {"ends_on": "2026-03-01"})
        self.assertEqual(response.status_code, 200)
        self.assertFormError(response.context["form"], "ends_on", "Ngày kết thúc phải sau ngày bắt đầu.")
        self.assertContains(response, 'value="Hội sách"')
        self.assertFalse(Event.objects.exists())

    def test_one_day_event_is_allowed(self):
        self.client.post(reverse("event-create"), GOOD | {"ends_on": "2026-03-10"})
        self.assertTrue(Event.objects.exists())

    def test_users_cannot_feature_their_own_event(self):
        self.client.post(reverse("event-create"), GOOD | {"is_featured": "on"})
        self.assertFalse(Event.objects.get().is_featured)

    def test_edit_updates_the_same_row(self):
        event = Event.objects.create(**GOOD)
        self.client.post(reverse("event-edit", args=[event.pk]), GOOD | {"seats": 80})
        self.assertEqual(Event.objects.get().seats, 80)
        self.assertEqual(self.client.get(reverse("event-edit", args=[999])).status_code, 404)

    def test_post_without_a_csrf_token_is_refused(self):
        strict = Client(enforce_csrf_checks=True)
        self.assertEqual(strict.post(reverse("event-create"), GOOD).status_code, 403)
        self.assertFalse(Event.objects.exists())
