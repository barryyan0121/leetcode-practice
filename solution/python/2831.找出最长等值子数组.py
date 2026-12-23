"""2831. 找出最长等值子数组"""

from collections import defaultdict


class Solution:
    def longestEqualSubarray(self, nums: list[int], k: int) -> int:
        pos_map: dict[int, list[int]] = defaultdict(list)
        for i, x in enumerate(nums):
            pos_map[x].append(i)
        ans = 0
        for pos in pos_map.values():
            left = 0
            for right, p in enumerate(pos):
                while p - pos[left] - (right - left) > k:
                    left += 1
                ans = max(ans, right - left + 1)
        return ans


if __name__ == "__main__":
    solution = Solution()
    test_cases = [
        ([1, 3, 2, 3, 1, 3], 3, 3),
        ([1, 1, 2, 2, 1, 1], 2, 4),
    ]
    for idx, (nums, k, expected) in enumerate(test_cases):
        result = solution.longestEqualSubarray(nums, k)
        assert (
            result == expected
        ), f"Case {idx} failed: expected {expected}, got {result}"
    print("All tests passed!")
