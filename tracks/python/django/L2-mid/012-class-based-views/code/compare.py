import setup_demo  # noqa: F401
from django.http import HttpRequest, HttpResponse
from django.test import RequestFactory
from django.views import View


class Hello(View):
    greeting = "Chào"

    def get(self, request: HttpRequest, name: str) -> HttpResponse:
        return HttpResponse(f"{self.greeting} {name}")


factory = RequestFactory()
print(Hello.as_view()(factory.get("/"), name="Lan").content.decode())
print(Hello.as_view(greeting="Xin chào")(factory.get("/"), name="Lan").content.decode())
response = Hello.as_view()(factory.post("/"), name="Lan")
print(response.status_code, response.headers["Allow"])
