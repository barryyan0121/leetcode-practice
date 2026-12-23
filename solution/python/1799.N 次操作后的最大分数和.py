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
            best = 0
            cur_i = mask
            while cur_i:
                lsb_i = cur_i & -cur_i
                i = lsb_i.bit_length() - 1
                cur_i ^= lsb_i
                cur_j = cur_i
                while cur_j:
                    lsb_j = cur_j & -cur_j
                    j = lsb_j.bit_length() - 1
                    cur_j ^= lsb_j
                    val = dp[mask ^ lsb_i ^ lsb_j] + step * g[i][j]
                    if val > best:
                        best = val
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
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
