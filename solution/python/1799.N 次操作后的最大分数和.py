"""1799. N 次操作后的最大分数和"""

from math import gcd


class Solution:
    def maxScore(self, nums: list[int]) -> int:
        m = len(nums)
        g = [[gcd(nums[i], nums[j]) for j in range(m)] for i in range(m)]
        dp = [0] * (1 << m)
        for mask in range(1, 1 << m):
            bits = mask.bit_count()
            if bits & 1:
                continue
            step = bits // 2
            # Fix the lowest set bit i to avoid redundant transitions
            lsb = mask & -mask
            i = lsb.bit_length() - 1
            rem = mask ^ lsb
            best = 0
            cur = rem
            while cur:
                lsb2 = cur & -cur
                j = lsb2.bit_length() - 1
                val = dp[rem ^ lsb2] + step * g[i][j]
                if val > best:
                    best = val
                cur ^= lsb2
            dp[mask] = best
        return dp[(1 << m) - 1]


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([1, 2], 1),
        ([3, 4, 6, 8], 11),
        ([1, 2, 3, 4, 5, 6], 14),
    ]
    for i, (nums, expected) in enumerate(test_cases):
        result = sol.maxScore(nums)
        assert result == expected, f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
