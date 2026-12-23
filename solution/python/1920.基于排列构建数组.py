"""1920. 基于排列构建数组"""


class Solution:
    def buildArray(self, nums: list[int]) -> list[int]:
        return [nums[x] for x in nums]


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([0, 2, 1, 5, 3, 4], [0, 1, 2, 4, 5, 3]),
        ([5, 0, 1, 2, 3, 4], [4, 5, 0, 1, 2, 3]),
    ]
    for i, (nums, expected) in enumerate(test_cases):
        result = sol.buildArray(nums)
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
