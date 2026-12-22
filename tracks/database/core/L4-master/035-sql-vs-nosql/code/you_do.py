def phones_of(user):
    """Exercise 3: read both the old and the new shape of the document."""
    if "phones" in user:
        return user["phones"]
    return [user["phone"]] if "phone" in user else []


if __name__ == "__main__":
    for user in [{"phone": "0901"}, {"phones": ["0902", "0903"]}, {}]:
        print(phones_of(user))
