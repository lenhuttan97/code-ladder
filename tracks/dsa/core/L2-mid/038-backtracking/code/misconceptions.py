def subsets_without_copy(nums):
    result, path = [], []

    def explore(start):
        result.append(path)
        for i in range(start, len(nums)):
            path.append(nums[i])
            explore(i + 1)
            path.pop()

    explore(0)
    return result


def subsets_without_undo(nums):
    result, path = [], []

    def explore(start):
        result.append(path[:])
        for i in range(start, len(nums)):
            path.append(nums[i])
            explore(i + 1)

    explore(0)
    return result


def subsets_wrong_skip(nums):
    result, path = [], []

    def explore(start):
        result.append(path[:])
        for i in range(start, len(nums)):
            if i > 0 and nums[i] == nums[i - 1]:
                continue
            path.append(nums[i])
            explore(i + 1)
            path.pop()

    explore(0)
    return result


print("no copy:   ", subsets_without_copy([1, 2]))
print("no undo:   ", subsets_without_undo([1, 2]))
print("wrong skip:", subsets_wrong_skip([1, 1]), "expected [[], [1], [1, 1]]")
