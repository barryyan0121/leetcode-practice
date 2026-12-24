"""3970. 最多 K 个连续相同字符的最短路径"""

import heapq
from typing import List


class Solution:
    def shortestPath(
        self, n: int, edges: List[List[int]], labels: str, k: int
    ) -> int:
        if n == 1:
            return 0
        adj: list[list[tuple[int, int]]] = [[] for _ in range(n)]
        for u, v, w in edges:
            adj[u].append((v, w))

        best_run = [k + 1] * n
        heap: list[tuple[int, int, int]] = [(0, 0, 1)]
        while heap:
            d, u, run = heapq.heappop(heap)
            if run >= best_run[u]:
                continue
            best_run[u] = run
            if u == n - 1:
                return d
            lu = labels[u]
            for v, w in adj[u]:
                nrun = run + 1 if labels[v] == lu else 1
                if nrun <= k and nrun < best_run[v]:
                    heapq.heappush(heap, (d + w, v, nrun))
        return -1


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        (3, [[0, 1, 1], [1, 2, 1], [0, 2, 3]], "aab", 1, 3),
        (3, [[0, 1, 1], [1, 2, 1], [0, 2, 3]], "aab", 2, 2),
        (3, [[0, 1, 1], [1, 2, 1]], "aaa", 2, -1),
    ]
    for idx, (n, edges, labels, k, expected) in enumerate(test_cases):
        result = sol.shortestPath(n, edges, labels, k)
        assert (
            result == expected
        ), f"Case {idx} failed: got {result}, expected {expected}"
    print("All test cases passed!")
