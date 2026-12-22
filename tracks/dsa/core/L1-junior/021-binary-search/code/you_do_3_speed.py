from search import first_true


def slowest_speed(piles, hours):
    def enough(speed):
        return sum((pile + speed - 1) // speed for pile in piles) <= hours

    return first_true(1, max(piles), enough)


if __name__ == "__main__":
    print(slowest_speed([3, 6, 7], 5))
