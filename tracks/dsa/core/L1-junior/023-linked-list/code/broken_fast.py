from reverse_list import from_list

slow = fast = from_list([1, 2, 3])
while fast is not None:
    slow = slow.next
    fast = fast.next.next
