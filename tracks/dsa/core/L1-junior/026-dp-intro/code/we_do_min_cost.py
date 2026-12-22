def min_cost(cost):
    total = [0] * (len(cost) + 1)
    for i in range(2, len(cost) + 1):
        one_step = total[i - 1] + cost[i - 1]
        two_steps = total[i - 2] + cost[i - 2]
        total[i] = min(one_step, two_steps)
    return total[-1]


if __name__ == "__main__":
    print(min_cost([10, 15, 20]))
    print(min_cost([1, 100, 1, 1, 100, 1]))
