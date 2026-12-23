"""1822. 数组元素积的符号"""


class Solution:
    def arraySign(self, nums: list[int]) -> int:
        sign = 1
        for x in nums:
            if x == 0:
                return 0
            if x < 0:
                sign = -sign
        return sign


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([-1, -2, -3, -4, 3, 2, 1], 1),
        ([1, 5, 0, 2, -3], 0),
        ([-1, 1, -1, 1, -1], -1),
    ]
    for i, (nums, expected) in enumerate(test_cases):
        result = sol.arraySign(nums)
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
