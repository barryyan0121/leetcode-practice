"""2699. 修改图中的边权"""

import heapq


class Solution:
    def modifiedGraphEdges(
        self,
        n: int,
        edges: list[list[int]],
        source: int,
        destination: int,
        target: int,
    ) -> list[list[int]]:
        g: list[list[tuple[int, int]]] = [[] for _ in range(n)]
        for idx, (u, v, _) in enumerate(edges):
            g[u].append((v, idx))
            g[v].append((u, idx))

        def dijkstra(phase: int, delta: int) -> list[int]:
            dist = [float("inf")] * n
            dist[source] = 0
            pq: list[tuple[int, int]] = [(0, source)]
            while pq:
                d, u = heapq.heappop(pq)
                if d > dist[u]:
                    continue
                for v, idx in g[u]:
                    w = edges[idx][2]
                    if w == -1:
                        w = 1
                    if phase == 1 and edges[idx][2] == -1:
                        nw = delta + dist1[v] - dist[u]
                        if nw > w:
                            edges[idx][2] = nw
                            w = nw
                    if d + w < dist[v]:
                        dist[v] = d + w
                        heapq.heappush(pq, (d + w, v))
            return [int(x) if x != float("inf") else 10**18 for x in dist]

        dist1 = dijkstra(0, 0)
        delta = target - dist1[destination]
        if delta < 0:
            return []

        dist2 = dijkstra(1, delta)
        if dist2[destination] < target:
            return []

        for e in edges:
            if e[2] == -1:
                e[2] = 1
        return edges


if __name__ == "__main__":
    solution = Solution()
    test_cases = [
        (5, [[4, 1, -1], [2, 0, -1], [0, 3, -1], [4, 3, -1]], 0, 1, 5, True),
        (3, [[0, 1, -1], [0, 2, 5]], 0, 2, 6, False),
        (4, [[1, 0, 4], [1, 2, 3], [2, 3, 5], [0, 3, -1]], 0, 2, 6, True),
    ]
    for idx, (n, edges, src, dst, target, possible) in enumerate(test_cases):
        res = solution.modifiedGraphEdges(n, [e[:] for e in edges], src, dst, target)
        if not possible:
            assert res == [], f"Case {idx} failed: expected [], got {res}"
        else:
            assert len(res) == len(edges), f"Case {idx} failed: invalid edges"
            g: list[list[tuple[int, int]]] = [[] for _ in range(n)]
            for u, v, w in res:
                assert 1 <= w <= 2 * 10**9
                g[u].append((v, w))
                g[v].append((u, w))
            dist = [float("inf")] * n
            dist[src] = 0
            pq = [(0, src)]
            while pq:
                d, u = heapq.heappop(pq)
                if d > dist[u]:
                    continue
                for v, w in g[u]:
                    if d + w < dist[v]:
                        dist[v] = d + w
                        heapq.heappush(pq, (d + w, v))
            assert (
                dist[dst] == target
            ), f"Case {idx} failed: shortest path {dist[dst]} != {target}"
    print("All tests passed!")
