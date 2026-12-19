"""1595. 连通两组点的最小成本"""


class Solution:
    def connectTwoGroups(self, cost: list[list[int]]) -> int:
        m, n = len(cost), len(cost[0])
        min_col = [min(cost[i][j] for i in range(m)) for j in range(n)]
        full = 1 << n
        inf = 10**18
        dp = [inf] * full
        dp[0] = 0

        for i in range(m):
            ndp = [inf] * full
            for mask in range(full):
                if dp[mask] == inf:
                    continue
                for j in range(n):
                    nmask = mask | (1 << j)
                    val = dp[mask] + cost[i][j]
                    if val < ndp[nmask]:
                        ndp[nmask] = val
            dp = ndp

        ans = inf
        for mask in range(full):
            if dp[mask] == inf:
                continue
            extra = sum(min_col[j] for j in range(n) if not (mask & (1 << j)))
            if dp[mask] + extra < ans:
                ans = dp[mask] + extra
        return ans


if __name__ == "__main__":
    test_cases = [
        ([[15, 96], [36, 2]], 17),
        ([[1, 3, 5], [4, 1, 1], [1, 5, 3]], 4),
        ([[2, 5, 1], [3, 4, 7], [8, 1, 2], [6, 2, 4], [3, 8, 8]], 10),
    ]
    for _, (cost, expected) in enumerate(test_cases):
        assert Solution().connectTwoGroups(cost) == expected
