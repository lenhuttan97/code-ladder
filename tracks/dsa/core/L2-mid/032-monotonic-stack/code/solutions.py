def daily_temperatures(temperatures: list[int]) -> list[int]:
    result = [0] * len(temperatures)
    waiting: list[int] = []
    for day, temperature in enumerate(temperatures):
        while waiting and temperatures[waiting[-1]] < temperature:
            earlier = waiting.pop()
            result[earlier] = day - earlier
        waiting.append(day)
    return result


def car_fleet(target: int, positions: list[int], speeds: list[int]) -> int:
    fleets: list[float] = []
    for position, speed in sorted(zip(positions, speeds), reverse=True):
        arrival = (target - position) / speed
        if not fleets or arrival > fleets[-1]:
            fleets.append(arrival)
    return len(fleets)


def generate_parentheses(n: int) -> list[str]:
    result: list[str] = []
    stack: list[str] = []

    def build(opened: int, closed: int) -> None:
        if closed == n:
            result.append("".join(stack))
            return
        if opened < n:
            stack.append("(")
            build(opened + 1, closed)
            stack.pop()
        if closed < opened:
            stack.append(")")
            build(opened, closed + 1)
            stack.pop()

    build(0, 0)
    return result


def next_greater(nums: list[int]) -> list[int]:
    result = [-1] * len(nums)
    waiting: list[int] = []
    for i, value in enumerate(nums):
        while waiting and nums[waiting[-1]] < value:
            result[waiting.pop()] = value
        waiting.append(i)
    return result


def previous_smaller(nums: list[int]) -> list[int]:
    result = []
    stack: list[int] = []
    for value in nums:
        while stack and stack[-1] >= value:
            stack.pop()
        result.append(stack[-1] if stack else -1)
        stack.append(value)
    return result
