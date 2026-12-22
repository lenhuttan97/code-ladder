"""Exercise 2: bring every stored version to the newest one, one small step at a time."""


def v1_to_v2(message):
    return message | {"version": 2, "currency": "VND"}


def v2_to_v3(message):
    first, _, last = message["customer"].partition(" ")
    rest = {key: value for key, value in message.items() if key != "customer"}
    return rest | {"version": 3, "first_name": first, "last_name": last}


STEPS = {1: v1_to_v2, 2: v2_to_v3}
LATEST = 3


def upcast(message):
    version = message.get("version", 1)
    if version > LATEST:
        raise ValueError(f"version {version} is newer than this program")
    while version < LATEST:
        message = STEPS[version](message)
        version = message["version"]
    return message


if __name__ == "__main__":
    print(upcast({"id": 1, "total": 5, "customer": "Lan Tran"}))
