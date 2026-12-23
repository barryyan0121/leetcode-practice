"""2807. 在链表中插入最大公约数"""

from math import gcd
from typing import Optional


class ListNode:
    def __init__(self, val: int = 0, next: Optional["ListNode"] = None):
        self.val = val
        self.next = next


class Solution:
    def insertGreatestCommonDivisors(
        self, head: Optional[ListNode]
    ) -> Optional[ListNode]:
        cur = head
        while cur and cur.next:
            cur.next = ListNode(gcd(cur.val, cur.next.val), cur.next)
            cur = cur.next.next
        return head


def build_list(vals: list[int]) -> Optional[ListNode]:
    dummy = ListNode()
    cur = dummy
    for v in vals:
        cur.next = ListNode(v)
        cur = cur.next
    return dummy.next


def to_list(head: Optional[ListNode]) -> list[int]:
    res: list[int] = []
    while head:
        res.append(head.val)
        head = head.next
    return res


if __name__ == "__main__":
    solution = Solution()
    test_cases = [
        ([18, 6, 10, 3], [18, 6, 6, 2, 10, 1, 3]),
        ([7], [7]),
    ]
    for idx, (vals, expected) in enumerate(test_cases):
        result = to_list(solution.insertGreatestCommonDivisors(build_list(vals)))
        assert (
            result == expected
        ), f"Case {idx} failed: expected {expected}, got {result}"
    print("All tests passed!")
