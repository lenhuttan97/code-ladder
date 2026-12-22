from linked_list import LinkedList


def get(linked_list, index):
    if index < 0:
        raise IndexError(index)
    current = linked_list.head
    for _ in range(index):
        if current is None:
            break
        current = current.next
    if current is None:
        raise IndexError(index)
    return current.value


letters = LinkedList()
for letter in "abc":
    letters.add_last(letter)
print(get(letters, 2))
try:
    get(letters, 3)
except IndexError:
    print("ngoài khoảng")
