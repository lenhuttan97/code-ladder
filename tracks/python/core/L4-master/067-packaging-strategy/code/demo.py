from copy import deepcopy

from resolver import INDEX, resolve

ANY = ((0, 0), (99, 0))
wanted = [("web", *ANY), ("report", *ANY)]


def show(result):
    return ", ".join(f"{name} {'.'.join(map(str, version))}" for name, version in sorted(result.items()))


monday = resolve(wanted, INDEX)
print("monday:   ", show(monday))

tuesday_index = deepcopy(INDEX)
tuesday_index["http"][(1, 6)] = {}
print("tuesday:  ", show(resolve(wanted, tuesday_index)))
print("with lock:", show(monday))
