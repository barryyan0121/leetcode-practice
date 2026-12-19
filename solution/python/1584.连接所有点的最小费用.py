"""1584. 连接所有点的最小费用"""


class Solution:
    def minCostConnectPoints(self, points: list[list[int]]) -> int:
        n = len(points)
        visited = [False] * n
        min_dist = [10**18] * n
        min_dist[0] = 0
        total = 0

        for _ in range(n):
            u = -1
            for i in range(n):
                if not visited[i] and (u == -1 or min_dist[i] < min_dist[u]):
                    u = i
            visited[u] = True
            total += min_dist[u]
            ux, uy = points[u]
            for v in range(n):
                if not visited[v]:
                    d = abs(ux - points[v][0]) + abs(uy - points[v][1])
                    if d < min_dist[v]:
                        min_dist[v] = d

        return total


if __name__ == "__main__":
    test_cases = [
        ([[0, 0], [2, 2], [3, 10], [5, 2], [7, 0]], 20),
        ([[3, 12], [-2, 5], [-4, 1]], 18),
        ([[0, 0]], 0),
    ]
    for _, (points, expected) in enumerate(test_cases):
        assert Solution().minCostConnectPoints(points) == expected
