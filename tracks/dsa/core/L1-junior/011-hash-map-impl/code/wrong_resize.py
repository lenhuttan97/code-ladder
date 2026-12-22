buckets = [[], [5], [], []]
print("Trước:", 5 in buckets[5 % len(buckets)])
buckets = buckets + [[], [], [], []]
print("Sau:", 5 in buckets[5 % len(buckets)])
