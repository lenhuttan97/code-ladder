from reverse_list import from_list, reverse


def is_palindrome(head):
    slow = fast = head
    while fast is not None and fast.next is not None:
        slow = slow.next
        fast = fast.next.next
    left, right = head, reverse(slow)
    while right is not None:
        if left.val != right.val:
            return False
        left = left.next
        right = right.next
    return True


if __name__ == "__main__":
    print(is_palindrome(from_list([1, 2, 2, 1])))
    print(is_palindrome(from_list([1, 2])))
