"""A feature flag lets unfinished code live on main without users seeing it."""
import os


def search_enabled(env=os.environ):
    return env.get("FEATURE_SEARCH") == "on"


def home_page(env=os.environ):
    parts = ["products"]
    if search_enabled(env):
        parts.insert(0, "search box")
    return parts


if __name__ == "__main__":
    print(home_page({}))
    print(home_page({"FEATURE_SEARCH": "on"}))
