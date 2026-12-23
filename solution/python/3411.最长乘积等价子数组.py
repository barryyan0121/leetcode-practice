"""3411. 最长乘积等价子数组"""

from math import gcd, lcm


class Solution:
    def maxLength(self, nums: list[int]) -> int:
        n = len(nums)
        ans = 1
        for i in range(n):
            prod = nums[i]
            g = nums[i]
            l = nums[i]
            for j in range(i + 1, n):
                prod *= nums[j]
                g = gcd(g, nums[j])
                l = lcm(l, nums[j])
                if prod == g * l:
                    ans = max(ans, j - i + 1)
        return ans


if __name__ == "__main__":
    solution = Solution()
    test_cases = [
        ([1, 2, 1, 2, 1, 1, 1], 5),
        ([2, 3, 4, 5, 6], 3),
        ([1, 2, 3, 1, 4, 5, 1], 5),
    ]
    for idx, (nums, expected) in enumerate(test_cases):
        result = solution.maxLength(nums)
        assert (
            result == expected
        ), f"Case {idx} failed: expected {expected}, got {result}"
    print("All tests passed!")
