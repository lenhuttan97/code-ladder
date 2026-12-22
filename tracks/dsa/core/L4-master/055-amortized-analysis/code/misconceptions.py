def thrashing(operations):
    """Shrink as soon as the array is half empty: push and pop at the border copy every time."""
    capacity, size, copies = 1024, 1024, 0
    for step in range(operations):
        if step % 2 == 0:
            if size == capacity:
                copies += size
                capacity *= 2
            size += 1
        else:
            size -= 1
            if size <= capacity // 2:
                copies += size
                capacity //= 2
    return copies / operations


def one_slow_request(count):
    """Amortized O(1) says nothing about a single append."""
    from growth import append_costs
    return max(append_costs(count, lambda c: c * 2))


print("copies per operation when shrinking at 1/2:", thrashing(1000))
print("slowest of 1,000,000 appends:", one_slow_request(1_000_000))
