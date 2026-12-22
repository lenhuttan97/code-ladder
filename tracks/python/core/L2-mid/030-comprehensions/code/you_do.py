"""Solutions for the exercises."""


def long_words(text, minimum):
    return [word for word in text.split() if len(word) >= minimum]


def index_by_id(users):
    return {user["id"]: user for user in users}


def common_tags(posts):
    """Tags used by at least two posts."""
    tags = [tag for post in posts for tag in set(post["tags"])]
    return {tag for tag in tags if tags.count(tag) >= 2}
