"""3708. 最长斐波那契子数组"""


class Solution:
    def longestSubarray(self, nums: list[int]) -> int:
        n = len(nums)
        if n <= 2:
            return n
        ans = 2
        cur = 2
        for i in range(2, n):
            if nums[i] == nums[i - 1] + nums[i - 2]:
                cur += 1
                if cur > ans:
                    ans = cur
            else:
                cur = 2
        return ans


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([1, 1, 1, 1, 2, 3, 5, 1], 5),
        ([5, 2, 7, 9, 16], 5),
        ([1000000000, 1000000000, 1000000000], 2),
    ]
    for i, (nums, expected) in enumerate(test_cases):
        result = sol.longestSubarray(nums)
        assert result == expected, f"Case {i} failed: expected {expected}, got {result}"
    print(f"All {len(test_cases)} test cases passed!")
