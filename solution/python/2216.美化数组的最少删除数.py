"""2216. 美化数组的最少删除数"""


class Solution:
    def minDeletion(self, nums: list[int]) -> int:
        kept = 0
        prev = -1
        for x in nums:
            if kept % 2 == 1 and x == prev:
                continue
            prev = x
            kept += 1
        if kept % 2 == 1:
            kept -= 1
        return len(nums) - kept


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([1, 1, 2, 3, 5], 1),
        ([1, 1, 2, 2, 3, 3], 2),
    ]
    for i, (nums, expected) in enumerate(test_cases):
        result = sol.minDeletion(nums)
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
