import json


def load_age(text: str) -> int:
    return json.loads(text)["age"]


print(load_age('{"age": "12"}') + 1)
