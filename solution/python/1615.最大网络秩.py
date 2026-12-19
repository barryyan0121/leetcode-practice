"""1615. 最大网络秩"""


class Solution:
    def maximalNetworkRank(self, n: int, roads: list[list[int]]) -> int:
        degree = [0] * n
        connected = [[False] * n for _ in range(n)]
        for u, v in roads:
            degree[u] += 1
            degree[v] += 1
            connected[u][v] = True
            connected[v][u] = True

        best = 0
        for i in range(n):
            for j in range(i + 1, n):
                rank = degree[i] + degree[j] - (1 if connected[i][j] else 0)
                if rank > best:
                    best = rank
        return best


if __name__ == "__main__":
    test_cases = [
        ((4, [[0, 1], [0, 3], [1, 2], [1, 3]]), 4),
        ((5, [[0, 1], [0, 3], [1, 2], [1, 3], [2, 3], [2, 4]]), 5),
        ((8, [[0, 1], [1, 2], [2, 3], [2, 4], [5, 6], [5, 7]]), 5),
    ]
    for _, (args, expected) in enumerate(test_cases):
        assert Solution().maximalNetworkRank(*args) == expected
