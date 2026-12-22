people = [("Vinh", "Lan"), ("Hà Nội", "Minh"), ("Vinh", "Bình"), ("Hà Nội", "An")]
by_name = sorted(people, key=lambda p: p[1])
by_city = sorted(by_name, key=lambda p: p[0], reverse=True)
for city, name in by_city:
    print(f"{city} - {name}")
