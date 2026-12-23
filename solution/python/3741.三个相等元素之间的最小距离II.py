"""3741. 三个相等元素之间的最小距离II"""

from collections import defaultdict


class Solution:
    def minimumDistance(self, nums: list[int]) -> int:
        pos: dict[int, list[int]] = defaultdict(list)
        ans = float("inf")
        for idx, x in enumerate(nums):
            p = pos[x]
            p.append(idx)
            if len(p) >= 3:
                dist = 2 * (p[-1] - p[-3])
                if dist < ans:
                    ans = dist
        return -1 if ans == float("inf") else int(ans)


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([1, 2, 1, 1, 3], 6),
        ([1, 1, 2, 3, 2, 1, 2], 8),
        ([1], -1),
    ]
    for i, (nums, expected) in enumerate(test_cases):
        result = sol.minimumDistance(nums)
        assert result == expected, f"Case {i} failed: expected {expected}, got {result}"
    print(f"All {len(test_cases)} test cases passed!")
