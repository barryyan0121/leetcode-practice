"""2475. 数组中不等三元组的数目"""

from collections import Counter


class Solution:
    def unequalTriplets(self, nums: list[int]) -> int:
        n = len(nums)
        ans = 0
        left = 0
        for c in Counter(nums).values():
            right = n - left - c
            ans += left * c * right
            left += c
        return ans


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([4, 4, 2, 4, 3], 3),
        ([1, 1, 1, 1, 1], 0),
    ]
    for i, (nums, expected) in enumerate(test_cases):
        result = sol.unequalTriplets(nums)
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
