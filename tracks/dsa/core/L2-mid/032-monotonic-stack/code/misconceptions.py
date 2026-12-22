from solutions import next_greater


def temperatures_by_value(temperatures):
    result, waiting = [0] * len(temperatures), []
    for day, temperature in enumerate(temperatures):
        while waiting and waiting[-1] < temperature:
            result[temperatures.index(waiting.pop())] = day
        waiting.append(temperature)
    return result


def next_greater_with_if(nums):
    result, waiting = [-1] * len(nums), []
    for i, value in enumerate(nums):
        if waiting and nums[waiting[-1]] < value:
            result[waiting.pop()] = value
        waiting.append(i)
    return result


print("stack of values:", temperatures_by_value([30, 40, 30, 50]), "expected [1, 2, 1, 0]")
print("if instead of while:", next_greater_with_if([3, 2, 1, 4]), "expected", next_greater([3, 2, 1, 4]))
