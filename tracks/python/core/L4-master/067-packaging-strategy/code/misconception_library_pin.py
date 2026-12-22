from resolver import INDEX, resolve

library_pins = {
    "a": {(1, 0): {"http": ((1, 4), (1, 5))}},
    "b": {(1, 0): {"http": ((1, 5), (1, 6))}},
    "http": INDEX["http"],
}
library_ranges = {
    "a": {(1, 0): {"http": ((1, 4), (2, 0))}},
    "b": {(1, 0): {"http": ((1, 5), (2, 0))}},
    "http": INDEX["http"],
}
wanted = [("a", (0, 0), (9, 0)), ("b", (0, 0), (9, 0))]
print("libraries pin exactly:", resolve(wanted, library_pins))
print("libraries give ranges:", resolve(wanted, library_ranges))
