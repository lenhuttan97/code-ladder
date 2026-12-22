env = {"DEBUG": "False"}
print("bool:", bool(env["DEBUG"]))
print("compared:", env["DEBUG"].lower() in {"1", "true", "yes"})
