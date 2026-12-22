import dis

counter = 0


def increment():
    global counter
    counter += 1


names = [i.opname for i in dis.get_instructions(increment)]
print([name for name in names if name not in ("RESUME", "LOAD_CONST", "RETURN_VALUE")])
