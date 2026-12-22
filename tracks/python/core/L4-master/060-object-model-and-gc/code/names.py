import sys

a = ["tea"]
b = a
b.append("milk")
print(a, a is b)

alone = object()
start = sys.getrefcount(alone)
box = [alone, alone]
print("references added by the list:", sys.getrefcount(alone) - start)
box.clear()
print("after clear:", sys.getrefcount(alone) - start)
