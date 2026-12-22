from solutions import build, to_list


def remove_nth_without_dummy(head, n):
    lead = follow = head
    for _ in range(n):
        lead = lead.next
    while lead.next:
        lead, follow = lead.next, follow.next
    follow.next = follow.next.next
    return head


try:
    remove_nth_without_dummy(build([1, 2, 3]), 3)
except AttributeError as error:
    print("no dummy:", error)


def split_without_cut(head):
    slow = fast = head
    while fast.next and fast.next.next:
        slow, fast = slow.next, fast.next.next
    return head, slow.next


first, second = split_without_cut(build([1, 2, 3, 4]))
print("not cut:", to_list(first), to_list(second))
