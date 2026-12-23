"""3644. 排序排列"""


class Solution:
    def sortPermutation(self, nums: list[int]) -> int:
        ans = -1
        for i, x in enumerate(nums):
            if i != x:
                ans &= x
        return 0 if ans == -1 else ans


if __name__ == "__main__":
    solution = Solution()
    test_cases = [
        ([0, 3, 2, 1], 1),
        ([0, 1, 3, 2], 2),
        ([3, 2, 1, 0], 0),
        ([0, 1, 2, 3], 0),
    ]
    for idx, (nums, expected) in enumerate(test_cases):
        result = solution.sortPermutation(nums)
        assert (
            result == expected
        ), f"Case {idx} failed: expected {expected}, got {result}"
    print("All tests passed!")
