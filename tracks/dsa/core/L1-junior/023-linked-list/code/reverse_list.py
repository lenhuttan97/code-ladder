class ListNode:
    def __init__(self, val, next=None):
        self.val = val
        self.next = next


def from_list(values):
    head = None
    for value in reversed(values):
        head = ListNode(value, head)
    return head


def to_list(head):
    values = []
    while head is not None:
        values.append(head.val)
        head = head.next
    return values


def reverse(head):
    done = None
    current = head
    while current is not None:
        rest = current.next
        current.next = done
        done = current
        current = rest
    return done


if __name__ == "__main__":
    print(to_list(reverse(from_list([1, 2, 3]))), to_list(reverse(None)))
