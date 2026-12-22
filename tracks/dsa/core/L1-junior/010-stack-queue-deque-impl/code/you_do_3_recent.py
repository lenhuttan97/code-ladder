from collections import deque

recent = deque(maxlen=3)
for query in "abcde":
    recent.append(query)
print(list(recent))
