import setup_demo  # noqa: F401

from config.urls import router

for url in router.urls:
    route = str(url.pattern)
    if "format" not in route and url.name != "api-root":
        methods = "/".join(method.upper() for method in url.callback.actions)
        print(f"{methods:22} {route}")
