print("else without position:")
try:
    compile("[n for n in range(5) if n % 2 else 0]", "example", "exec")
except SyntaxError as error:
    print("  SyntaxError:", error.msg)

rows = [[1, 2], [3, 4]]
print("wrong order of for:")
try:
    print([value for value in row for row in rows])
except NameError as error:
    print("  NameError:", error)

users = [{"name": "Lan", "city": "Huế"}, {"name": "Lan", "city": "Đà Nẵng"}]
print("duplicate keys:", {user["name"]: user["city"] for user in users})

names = ["Lan", "Minh"]
print("side effect:", [print(" ", name) for name in names])
