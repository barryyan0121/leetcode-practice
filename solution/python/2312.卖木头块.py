"""2312. 卖木头块"""


class Solution:
    def sellingWood(self, m: int, n: int, prices: list[list[int]]) -> int:
        dp = [[0] * (n + 1) for _ in range(m + 1)]
        for h, w, p in prices:
            if p > dp[h][w]:
                dp[h][w] = p

        for h in range(1, m + 1):
            for w in range(1, n + 1):
                best = dp[h][w]
                for k in range(1, h // 2 + 1):
                    val = dp[k][w] + dp[h - k][w]
                    if val > best:
                        best = val
                for k in range(1, w // 2 + 1):
                    val = dp[h][k] + dp[h][w - k]
                    if val > best:
                        best = val
                dp[h][w] = best
        return dp[m][n]


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        (3, 5, [[1, 4, 2], [2, 2, 7], [2, 1, 3]], 19),
        (4, 6, [[3, 2, 10], [1, 4, 2], [4, 1, 3]], 32),
    ]
    for i, (m, n, prices, expected) in enumerate(test_cases):
        result = sol.sellingWood(m, n, prices)
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
