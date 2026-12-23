"""3686. 稳定子序列的数量"""


class Solution:
    def countStableSubsequences(self, nums: list[int]) -> int:
        mod = 10**9 + 7
        even1 = even2 = odd1 = odd2 = 0
        for x in nums:
            if x % 2 == 0:
                even2 = (even2 + even1) % mod
                even1 = (even1 + 1 + odd1 + odd2) % mod
            else:
                odd2 = (odd2 + odd1) % mod
                odd1 = (odd1 + 1 + even1 + even2) % mod
        return (even1 + even2 + odd1 + odd2) % mod


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([1, 3, 5], 6),
        ([2, 3, 4, 2], 14),
    ]
    for i, (nums, expected) in enumerate(test_cases):
        result = sol.countStableSubsequences(nums)
        assert result == expected, f"Case {i} failed: expected {expected}, got {result}"
    print(f"All {len(test_cases)} test cases passed!")
