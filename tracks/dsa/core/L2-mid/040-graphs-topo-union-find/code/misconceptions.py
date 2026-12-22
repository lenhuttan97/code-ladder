from solutions import can_finish


def has_cycle_with_one_seen_set(n, prerequisites):
    needs = [[] for _ in range(n)]
    for course, required in prerequisites:
        needs[course].append(required)
    seen = set()

    def visit(course):
        if course in seen:
            return True
        seen.add(course)
        return any(visit(required) for required in needs[course])

    return visit(0)


diamond = [[0, 1], [0, 2], [1, 3], [2, 3]]
print("one seen set says cycle:", has_cycle_with_one_seen_set(4, diamond), "| can finish:", can_finish(4, diamond))

parent = [0, 1, 2]


def find(item):
    while parent[item] != item:
        item = parent[item]
    return item


parent[0] = 1
parent[0] = 2
print("union without find:", find(0) == find(1), "expected True")
