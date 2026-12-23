"""3702. 按位异或非零的最长子序列"""


class Solution:
    def longestSubsequence(self, nums: list[int]) -> int:
        total_xor = 0
        has_nonzero = False
        for x in nums:
            total_xor ^= x
            if x != 0:
                has_nonzero = True
        if not has_nonzero:
            return 0
        return len(nums) if total_xor != 0 else len(nums) - 1


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([1, 2, 3], 2),
        ([2, 3, 4], 3),
        ([0, 0, 0], 0),
    ]
    for i, (nums, expected) in enumerate(test_cases):
        result = sol.longestSubsequence(nums)
        assert result == expected, f"Case {i} failed: expected {expected}, got {result}"
    print(f"All {len(test_cases)} test cases passed!")
