"""2130. 链表最大孪生和"""


class ListNode:
    def __init__(self, val: int = 0, next: "ListNode | None" = None):
        self.val = val
        self.next = next


class Solution:
    def pairSum(self, head: ListNode | None) -> int:
        vals: list[int] = []
        while head:
            vals.append(head.val)
            head = head.next
        n = len(vals)
        return max(vals[i] + vals[n - 1 - i] for i in range(n // 2))


def _build_list(vals: list[int]) -> ListNode | None:
    dummy = ListNode()
    cur = dummy
    for v in vals:
        cur.next = ListNode(v)
        cur = cur.next
    return dummy.next


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([5, 4, 2, 1], 6),
        ([4, 2, 2, 3], 7),
        ([1, 100000], 100001),
    ]
    for i, (vals, expected) in enumerate(test_cases):
        result = sol.pairSum(_build_list(vals))
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
