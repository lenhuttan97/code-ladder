class TwoStackQueue:
    """Exercise 1 (LeetCode 232): every item moves between the stacks once."""

    def __init__(self):
        self.incoming, self.outgoing, self.moves = [], [], 0

    def push(self, item):
        self.incoming.append(item)

    def pop(self):
        if not self.outgoing:
            while self.incoming:
                self.outgoing.append(self.incoming.pop())
                self.moves += 1
        return self.outgoing.pop()


def next_greater(numbers):
    """Exercise 2: also count how often an index is popped."""
    answer, waiting, pops = [-1] * len(numbers), [], 0
    for index, number in enumerate(numbers):
        while waiting and numbers[waiting[-1]] < number:
            answer[waiting.pop()] = number
            pops += 1
        waiting.append(index)
    return answer, pops


def binary_counter_flips(count):
    """Completion problem: bits flipped while counting from 0 to `count`."""
    return sum((number ^ (number + 1)).bit_count() for number in range(count))


if __name__ == "__main__":
    print("flips for 1,000 increments:", binary_counter_flips(1000))
    queue = TwoStackQueue()
    for item in range(1000):
        queue.push(item)
    print("first out:", queue.pop(), "moves:", queue.moves)
    print(next_greater([2, 1, 5, 3, 4]))
