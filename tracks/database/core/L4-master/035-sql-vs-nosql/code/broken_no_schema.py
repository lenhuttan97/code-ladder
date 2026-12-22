users = [
    {"name": "Lan", "phone": "0901"},
    {"name": "Minh", "phones": ["0902", "0903"]},
]

for user in users:
    print(user["name"], user["phone"])
