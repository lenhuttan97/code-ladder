from estimate import average_per_second

events = [("quiet hour", 50_000), ("lunch flash sale", 1_800_000)]
total = sum(count for _, count in events)
print(f"average over the day: {average_per_second(total):.0f}/s")
for name, count in events:
    print(f"{name}: {count / 3600:.0f}/s")
