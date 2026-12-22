tasks = [("báo cáo", 2, 60), ("email", 1, 10), ("họp", 1, 45)]
for name, priority, minutes in sorted(tasks, key=lambda t: (t[1], -t[2])):
    print(name)
