"""2218. 从栈中取出 K 个硬币的最大面值和"""


class Solution:
    def maxValueOfCoins(self, piles: list[list[int]], k: int) -> int:
        dp = [0] * (k + 1)
        max_taken = 0
        for pile in piles:
            m = min(len(pile), k)
            prefix = [0] * (m + 1)
            for idx in range(m):
                prefix[idx + 1] = prefix[idx] + pile[idx]
            max_taken = min(max_taken + m, k)
            for j in range(max_taken, 0, -1):
                best = dp[j]
                limit = min(m, j)
                for take in range(1, limit + 1):
                    val = dp[j - take] + prefix[take]
                    if val > best:
                        best = val
                dp[j] = best
        return dp[k]


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([[1, 100, 3], [7, 8, 9]], 2, 101),
        ([[100], [100], [100], [100], [100], [100], [1, 1, 1, 1, 1, 1, 700]], 7, 706),
    ]
    for i, (piles, k, expected) in enumerate(test_cases):
        result = sol.maxValueOfCoins(piles, k)
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
