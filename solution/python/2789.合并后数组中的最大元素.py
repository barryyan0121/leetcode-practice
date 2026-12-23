"""2789. 合并后数组中的最大元素"""


class Solution:
    def maxArrayValue(self, nums: list[int]) -> int:
        cur = nums[-1]
        for i in range(len(nums) - 2, -1, -1):
            if nums[i] <= cur:
                cur += nums[i]
            else:
                cur = nums[i]
        return cur


if __name__ == "__main__":
    solution = Solution()
    test_cases = [
        ([2, 3, 7, 9, 3], 21),
        ([5, 3, 3], 11),
    ]
    for idx, (nums, expected) in enumerate(test_cases):
        result = solution.maxArrayValue(nums)
        assert (
            result == expected
        ), f"Case {idx} failed: expected {expected}, got {result}"
    print("All tests passed!")
