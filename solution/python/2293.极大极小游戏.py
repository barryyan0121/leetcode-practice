"""2293. 极大极小游戏"""


class Solution:
    def minMaxGame(self, nums: list[int]) -> int:
        while len(nums) > 1:
            nums = [
                (
                    min(nums[2 * i], nums[2 * i + 1])
                    if i % 2 == 0
                    else max(nums[2 * i], nums[2 * i + 1])
                )
                for i in range(len(nums) // 2)
            ]
        return nums[0]


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([1, 3, 5, 2, 4, 8, 2, 2], 1),
        ([3], 3),
    ]
    for i, (nums, expected) in enumerate(test_cases):
        result = sol.minMaxGame(nums)
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
