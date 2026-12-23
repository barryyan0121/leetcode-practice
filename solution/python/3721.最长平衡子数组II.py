"""3721. 最长平衡子数组II"""


class Solution:
    def longestBalanced(self, nums: list[int]) -> int:
        n = len(nums)
        size = 4 * n
        mn = [0] * size
        mx = [0] * size
        lazy = [0] * size

        def apply(node: int, val: int) -> None:
            mn[node] += val
            mx[node] += val
            lazy[node] += val

        def push(node: int) -> None:
            if lazy[node]:
                v = lazy[node]
                apply(node * 2, v)
                apply(node * 2 + 1, v)
                lazy[node] = 0

        def update(node: int, l: int, r: int, ql: int, qr: int, val: int) -> None:
            if ql <= l and r <= qr:
                apply(node, val)
                return
            push(node)
            mid = (l + r) // 2
            if ql <= mid:
                update(node * 2, l, mid, ql, qr, val)
            if qr > mid:
                update(node * 2 + 1, mid + 1, r, ql, qr, val)
            left, right = node * 2, node * 2 + 1
            mn[node] = mn[left] if mn[left] < mn[right] else mn[right]
            mx[node] = mx[left] if mx[left] > mx[right] else mx[right]

        def find_first_zero(node: int, l: int, r: int, ql: int, qr: int) -> int:
            if qr < l or r < ql or mn[node] > 0 or mx[node] < 0:
                return -1
            if l == r:
                return l
            push(node)
            mid = (l + r) // 2
            res = find_first_zero(node * 2, l, mid, ql, qr)
            if res != -1:
                return res
            return find_first_zero(node * 2 + 1, mid + 1, r, ql, qr)

        last_pos: dict[int, int] = {}
        ans = 0
        for r, x in enumerate(nums):
            prev = last_pos.get(x, -1)
            val = 1 if x % 2 == 0 else -1
            update(1, 0, n - 1, prev + 1, r, val)
            last_pos[x] = r
            l = find_first_zero(1, 0, n - 1, 0, r)
            if l != -1 and r - l + 1 > ans:
                ans = r - l + 1
        return ans


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([2, 5, 4, 3], 4),
        ([3, 2, 2, 5, 4], 5),
        ([1, 2, 3, 2], 3),
        ([2, 2, 2], 0),
    ]
    for i, (nums, expected) in enumerate(test_cases):
        result = sol.longestBalanced(nums)
        assert result == expected, f"Case {i} failed: expected {expected}, got {result}"
    print(f"All {len(test_cases)} test cases passed!")
