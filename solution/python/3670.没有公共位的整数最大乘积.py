"""3670. 没有公共位的整数最大乘积"""


class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        mx = max(nums)
        m = mx.bit_length()
        size = 1 << m
        dp = [0] * size
        for x in nums:
            dp[x] = x

        for bit in range(m):
            step = 1 << bit
            for mask in range(size):
                if mask & step:
                    prev = dp[mask ^ step]
                    if prev > dp[mask]:
                        dp[mask] = prev

        full = size - 1
        ans = 0
        for x in set(nums):
            comp = dp[full ^ x]
            if comp:
                prod = x * comp
                if prod > ans:
                    ans = prod
        return ans


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([1, 2, 3, 4, 5, 6, 7], 12),
        ([5, 6, 4], 0),
        ([64, 8, 32], 2048),
    ]
    for i, (nums, expected) in enumerate(test_cases):
        result = sol.maxProduct(nums)
        assert result == expected, f"Case {i} failed: expected {expected}, got {result}"
    print(f"All {len(test_cases)} test cases passed!")
