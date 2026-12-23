"""3650. 边反转的最小路径总成本"""

import heapq


class Solution:
    def minCost(self, n: int, edges: list[list[int]]) -> int:
        g: list[list[tuple[int, int]]] = [[] for _ in range(n)]
        for u, v, w in edges:
            g[u].append((v, w))
            g[v].append((u, 2 * w))

        dist = [float("inf")] * n
        dist[0] = 0
        pq: list[tuple[int, int]] = [(0, 0)]
        while pq:
            d, u = heapq.heappop(pq)
            if u == n - 1:
                return int(d)
            if d > dist[u]:
                continue
            for v, w in g[u]:
                nd = d + w
                if nd < dist[v]:
                    dist[v] = nd
                    heapq.heappush(pq, (nd, v))
        return -1


if __name__ == "__main__":
    solution = Solution()
    test_cases = [
        (4, [[0, 1, 3], [3, 1, 1], [2, 3, 4], [0, 2, 2]], 5),
        (4, [[0, 2, 1], [2, 1, 1], [1, 3, 1], [2, 3, 3]], 3),
    ]
    for idx, (n, edges, expected) in enumerate(test_cases):
        result = solution.minCost(n, edges)
        assert (
            result == expected
        ), f"Case {idx} failed: expected {expected}, got {result}"
    print("All tests passed!")
