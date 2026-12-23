"""3693. 爬楼梯II"""


class Solution:
    def climbStairs(self, n: int, costs: list[int]) -> int:
        dp = [0] * (n + 1)
        for j in range(1, n + 1):
            best = float("inf")
            for step in (1, 2, 3):
                if j >= step:
                    cand = dp[j - step] + step * step + costs[j - 1]
                    if cand < best:
                        best = cand
            dp[j] = int(best)
        return dp[n]


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        (1, [5], 6),
        (3, [1, 2, 3], 9),
        (4, [1, 2, 3, 4], 13),
    ]
    for i, (n, costs, expected) in enumerate(test_cases):
        result = sol.climbStairs(n, costs)
        assert result == expected, f"Case {i} failed: expected {expected}, got {result}"
    print(f"All {len(test_cases)} test cases passed!")
