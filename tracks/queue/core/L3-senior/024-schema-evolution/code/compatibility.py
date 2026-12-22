"""A small schema registry check. Schema: {field: {"type": str, "default": ...}}."""


def can_read(reader, writer):
    """Problems a consumer with schema `reader` has with messages written with `writer`."""
    problems = []
    for name, field in reader.items():
        if name not in writer:
            if "default" not in field:
                problems.append(f"{name}: missing and has no default")
        elif writer[name]["type"] != field["type"]:
            problems.append(f"{name}: {writer[name]['type']} instead of {field['type']}")
    return problems


def check(old, new):
    return {
        "backward (new consumer, old messages)": can_read(new, old),
        "forward (old consumer, new messages)": can_read(old, new),
    }


V1 = {"id": {"type": "int"}, "total": {"type": "int"}}
CHANGES = {
    "add optional field": V1 | {"currency": {"type": "string", "default": "VND"}},
    "add required field": V1 | {"currency": {"type": "string"}},
    "remove field": {"id": {"type": "int"}},
    "change type": V1 | {"total": {"type": "string"}},
}

if __name__ == "__main__":
    for name, schema in CHANGES.items():
        print(name)
        for direction, problems in check(V1, schema).items():
            print("  ", direction + ":", problems or "ok")
