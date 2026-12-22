import heapq

patients = [("Lan", 3), ("Minh", 1), ("Hoa", 3), ("Tú", 2)]
waiting = []
for order, (name, level) in enumerate(patients):
    heapq.heappush(waiting, (level, order, name))
names = []
while waiting:
    level, order, name = heapq.heappop(waiting)
    names.append(name)
print(*names)
