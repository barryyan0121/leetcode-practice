"""3690. 拆分合并数组"""

from collections import deque


class Solution:
    def minSplitMerge(self, nums1: list[int], nums2: list[int]) -> int:
        start = tuple(nums1)
        target = tuple(nums2)
        if start == target:
            return 0

        n = len(nums1)
        q = deque([(start, 0)])
        vis = {start}

        while q:
            cur, dist = q.popleft()
            for l in range(n):
                for r in range(l, n):
                    sub = cur[l : r + 1]
                    rem = cur[:l] + cur[r + 1 :]
                    for pos in range(len(rem) + 1):
                        nxt = rem[:pos] + sub + rem[pos:]
                        if nxt == target:
                            return dist + 1
                        if nxt not in vis:
                            vis.add(nxt)
                            q.append((nxt, dist + 1))

        return -1


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([3, 1, 2], [1, 2, 3], 1),
        ([1, 1, 2, 3, 4, 5], [5, 4, 3, 2, 1, 1], 3),
        ([1, 2], [1, 2], 0),
    ]
    for i, (nums1, nums2, expected) in enumerate(test_cases):
        result = sol.minSplitMerge(nums1, nums2)
        assert result == expected, f"Case {i} failed: expected {expected}, got {result}"
    print(f"All {len(test_cases)} test cases passed!")
