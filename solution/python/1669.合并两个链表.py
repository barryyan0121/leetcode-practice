"""1669. 合并两个链表"""

from typing import Optional


class ListNode:
    def __init__(self, val: int = 0, next: Optional["ListNode"] = None):
        self.val = val
        self.next = next


class Solution:
    def mergeInBetween(
        self, list1: ListNode, a: int, b: int, list2: ListNode
    ) -> ListNode:
        prev_a = list1
        for _ in range(a - 1):
            assert prev_a.next is not None
            prev_a = prev_a.next

        after_b = prev_a
        for _ in range(b - a + 2):
            assert after_b is not None
            after_b = after_b.next

        prev_a.next = list2
        tail = list2
        while tail.next is not None:
            tail = tail.next
        tail.next = after_b
        return list1


if __name__ == "__main__":

    def build(vals: list[int]) -> ListNode:
        dummy = ListNode()
        cur = dummy
        for v in vals:
            cur.next = ListNode(v)
            cur = cur.next
        assert dummy.next is not None
        return dummy.next

    def to_list(head: Optional[ListNode]) -> list[int]:
        res: list[int] = []
        while head:
            res.append(head.val)
            head = head.next
        return res

    test_cases = [
        (
            ([10, 1, 13, 6, 9, 5], 3, 4, [1000000, 1000001, 1000002]),
            [10, 1, 13, 1000000, 1000001, 1000002, 5],
        ),
        (
            (
                [0, 1, 2, 3, 4, 5, 6],
                2,
                5,
                [1000000, 1000001, 1000002, 1000003, 1000004],
            ),
            [0, 1, 1000000, 1000001, 1000002, 1000003, 1000004, 6],
        ),
    ]
    for _, ((l1, a, b, l2), expected) in enumerate(test_cases):
        res = Solution().mergeInBetween(build(l1), a, b, build(l2))
        assert to_list(res) == expected
