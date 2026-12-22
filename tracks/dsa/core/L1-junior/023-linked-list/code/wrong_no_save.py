from reverse_list import from_list, to_list

done = None
current = from_list([1, 2, 3])
while current is not None:
    current.next = done
    done = current
    current = current.next
print(to_list(done))
