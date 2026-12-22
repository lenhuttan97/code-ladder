"""Find a deadlock: follow 'who waits for whom' until a name repeats."""


def find_cycle(waits_for):
    for start in waits_for:
        path = [start]
        while path[-1] in waits_for:
            following = waits_for[path[-1]]
            if following in path:
                return path[path.index(following):]
            path.append(following)
    return []


if __name__ == "__main__":
    print(find_cycle({"T1": "T2", "T2": "T3"}))
    print(find_cycle({"T1": "T2", "T2": "T3", "T3": "T1"}))
    print(find_cycle({"T4": "T1", "T1": "T2", "T2": "T1"}))
