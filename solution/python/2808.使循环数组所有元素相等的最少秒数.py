"""2808. 使循环数组所有元素相等的最少秒数"""

from collections import defaultdict


class Solution:
    def minimumSeconds(self, nums: list[int]) -> int:
        n = len(nums)
        positions: dict[int, list[int]] = defaultdict(list)
        for i, x in enumerate(nums):
            positions[x].append(i)
        ans = n
        for pos in positions.values():
            max_gap = pos[0] + n - pos[-1]
            for i in range(1, len(pos)):
                max_gap = max(max_gap, pos[i] - pos[i - 1])
            ans = min(ans, max_gap // 2)
        return ans


if __name__ == "__main__":
    solution = Solution()
    test_cases = [
        ([1, 2, 1, 2], 1),
        ([2, 1, 3, 3, 2], 2),
        ([5, 5, 5, 5], 0),
    ]
    for idx, (nums, expected) in enumerate(test_cases):
        result = solution.minimumSeconds(nums)
        assert (
            result == expected
        ), f"Case {idx} failed: expected {expected}, got {result}"
    print("All tests passed!")
