from django.contrib.auth.models import User
from django.core.cache import cache
from rest_framework.authtoken.models import Token
from rest_framework.test import APITestCase

from tasks.models import Project, Task


class PermissionTest(APITestCase):
    @classmethod
    def setUpTestData(cls):
        cls.lan, cls.minh, cls.hoa = (User.objects.create_user(n, password="con-meo-an-ca") for n in ("lan", "minh", "hoa"))
        cls.project = Project.objects.create(owner=cls.lan, name="Quán")
        cls.project.members.add(cls.minh)
        cls.task = Task.objects.create(project=cls.project, title="Mua ly")
        cls.task_url, cls.project_url = f"/api/tasks/{cls.task.pk}/", f"/api/projects/{cls.project.pk}/"

    def setUp(self):
        cache.clear()

    def statuses(self, method, url, data=None):
        result = []
        for user in (None, self.hoa, self.minh, self.lan):
            self.client.force_authenticate(user)
            result.append(getattr(self.client, method)(url, data).status_code)
        return result

    def test_matrix_stranger_outsider_member_owner(self):
        self.assertEqual(self.statuses("get", self.project_url), [401, 404, 200, 200])
        self.assertEqual(self.statuses("patch", self.project_url, {"name": "x"}), [401, 404, 403, 200])
        self.assertEqual(self.statuses("patch", self.task_url, {"is_done": True}), [401, 404, 200, 200])
        self.assertEqual(self.statuses("delete", self.task_url), [401, 404, 403, 204])

    def test_lists_never_show_other_projects(self):
        self.client.force_authenticate(self.hoa)
        self.assertEqual(self.client.get("/api/projects/").json(), [])
        self.assertEqual(self.client.get("/api/tasks/").json(), [])

    def test_cannot_put_a_task_into_a_foreign_project(self):
        secret = Project.objects.create(owner=self.hoa, name="Bí mật")
        self.client.force_authenticate(self.minh)
        for response in (
            self.client.post("/api/tasks/", {"project": secret.pk, "title": "x"}),
            self.client.patch(self.task_url, {"project": secret.pk}),
        ):
            self.assertEqual(response.status_code, 400)
            self.assertEqual(response.json(), {"project": ["Không có dự án này."]})

    def test_owner_comes_from_the_token(self):
        self.client.force_authenticate(self.minh)
        self.client.post("/api/projects/", {"name": "Mới", "owner": self.lan.pk})
        self.assertEqual(Project.objects.get(name="Mới").owner, self.minh)

    def test_token_login_and_revocation(self):
        token = self.client.post("/api/login/", {"username": "lan", "password": "con-meo-an-ca"}).json()["token"]
        self.client.credentials(HTTP_AUTHORIZATION=f"Token {token}")
        self.assertEqual(self.client.get("/api/projects/").status_code, 200)
        Token.objects.filter(user=self.lan).delete()
        self.assertEqual(self.client.get("/api/projects/").status_code, 401)

    def test_password_guessing_is_slowed_down(self):
        codes = [self.client.post("/api/login/", {"username": "lan", "password": "sai"}).status_code for _ in range(6)]
        self.assertEqual(codes, [400] * 5 + [429])
