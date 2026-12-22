import dis


def add(a, b):
    return a + b


def opcode():
    return next(i.opname for i in dis.get_instructions(add, adaptive=True) if i.opname.startswith("BINARY_OP"))


print("before:     ", opcode())
for number in range(1000):
    add(number, 1)
print("after ints: ", opcode())
for _ in range(1000):
    add("a", "b")
print("after texts:", opcode())
