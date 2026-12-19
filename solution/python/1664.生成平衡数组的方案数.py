"""1664. 生成平衡数组的方案数"""


class Solution:
    def waysToMakeFair(self, nums: list[int]) -> int:
        right_even = sum(nums[0::2])
        right_odd = sum(nums[1::2])
        left_even = 0
        left_odd = 0
        ans = 0

        for i, val in enumerate(nums):
            if i % 2 == 0:
                right_even -= val
            else:
                right_odd -= val

            if left_even + right_odd == left_odd + right_even:
                ans += 1

            if i % 2 == 0:
                left_even += val
            else:
                left_odd += val

        return ans


if __name__ == "__main__":
    test_cases = [
        ([2, 1, 6, 4], 1),
        ([1, 1, 1], 3),
        ([1, 2, 3], 0),
    ]
    for _, (nums, expected) in enumerate(test_cases):
        assert Solution().waysToMakeFair(nums) == expected
