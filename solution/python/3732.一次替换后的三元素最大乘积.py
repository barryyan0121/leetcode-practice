"""3732. 一次替换后的三元素最大乘积"""


class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        first = second = 0
        for x in nums:
            ax = abs(x)
            if ax >= first:
                second = first
                first = ax
            elif ax > second:
                second = ax
        return first * second * 100000


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([-5, 7, 0], 3500000),
        ([-4, -2, -1, -3], 1200000),
        ([0, 10, 0], 0),
    ]
    for i, (nums, expected) in enumerate(test_cases):
        result = sol.maxProduct(nums)
        assert result == expected, f"Case {i} failed: expected {expected}, got {result}"
    print(f"All {len(test_cases)} test cases passed!")
