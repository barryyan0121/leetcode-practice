"""1752. 检查数组是否经排序和轮转得到"""


class Solution:
    def check(self, nums: list[int]) -> bool:
        n = len(nums)
        drops = sum(nums[i] > nums[(i + 1) % n] for i in range(n))
        return drops <= 1


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([3, 4, 5, 1, 2], True),
        ([2, 1, 3, 4], False),
        ([1, 2, 3], True),
    ]
    for i, (nums, expected) in enumerate(test_cases):
        result = sol.check(nums)
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
