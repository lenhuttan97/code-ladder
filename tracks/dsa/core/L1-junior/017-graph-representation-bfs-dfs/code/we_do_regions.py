from graph import CITY


def count_regions(graph):
    visited = set()
    regions = 0
    for start in graph:
        if start in visited:
            continue
        regions += 1
        stack = [start]
        visited.add(start)
        while stack:
            current = stack.pop()
            for neighbor in graph[current]:
                if neighbor not in visited:
                    visited.add(neighbor)
                    stack.append(neighbor)
    return regions


if __name__ == "__main__":
    print(count_regions(CITY))
    print(count_regions({}))
