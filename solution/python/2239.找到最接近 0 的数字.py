"""2239. 找到最接近 0 的数字"""


class Solution:
    def findClosestNumber(self, nums: list[int]) -> int:
        return min(nums, key=lambda x: (abs(x), -x))


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([-4, -2, 1, 4, 8], 1),
        ([2, -1, 1], 1),
    ]
    for i, (nums, expected) in enumerate(test_cases):
        result = sol.findClosestNumber(nums)
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
