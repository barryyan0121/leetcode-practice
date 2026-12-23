"""2008. 出租车的最大盈利"""

from collections import defaultdict


class Solution:
    def maxTaxiEarnings(self, n: int, rides: list[list[int]]) -> int:
        by_end: dict[int, list[tuple[int, int]]] = defaultdict(list)
        for s, e, tip in rides:
            by_end[e].append((s, e - s + tip))

        dp = [0] * (n + 1)
        for i in range(1, n + 1):
            best = dp[i - 1]
            for s, earn in by_end[i]:
                if dp[s] + earn > best:
                    best = dp[s] + earn
            dp[i] = best
        return dp[n]


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        (5, [[2, 5, 4], [1, 5, 1]], 7),
        (
            20,
            [[1, 6, 1], [3, 10, 2], [10, 12, 3], [11, 12, 2], [12, 15, 2], [13, 18, 1]],
            20,
        ),
    ]
    for i, (n, rides, expected) in enumerate(test_cases):
        result = sol.maxTaxiEarnings(n, rides)
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
