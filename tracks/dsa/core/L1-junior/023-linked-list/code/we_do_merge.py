from reverse_list import ListNode, from_list, to_list


def merge(a, b):
    dummy = ListNode(None)
    tail = dummy
    while a is not None and b is not None:
        if a.val <= b.val:
            tail.next = a
            a = a.next
        else:
            tail.next = b
            b = b.next
        tail = tail.next
    tail.next = a if a is not None else b
    return dummy.next


if __name__ == "__main__":
    print(to_list(merge(from_list([1, 4, 6]), from_list([2, 4]))))
    print(to_list(merge(None, from_list([0]))))
