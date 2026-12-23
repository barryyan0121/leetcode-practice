"""3779. 得到互不相同元素的最少操作次数"""


class Solution:
    def minOperations(self, nums: list[int]) -> int:
        seen = set()
        for i in range(len(nums) - 1, -1, -1):
            if nums[i] in seen:
                return i // 3 + 1
            seen.add(nums[i])
        return 0


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([3, 8, 3, 6, 5, 8], 1),
        ([2, 2], 1),
        ([4, 3, 5, 1, 2], 0),
    ]
    for idx, (nums, expected) in enumerate(test_cases):
        result = sol.minOperations(nums)
        assert (
            result == expected
        ), f"Case {idx} failed: got {result}, expected {expected}"
    print("All test cases passed!")
