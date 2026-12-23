"""2642. 设计可以求最短路径的图类"""

import heapq


class Graph:
    def __init__(self, n: int, edges: list[list[int]]):
        self.n = n
        self.g: list[list[tuple[int, int]]] = [[] for _ in range(n)]
        for u, v, w in edges:
            self.g[u].append((v, w))

    def addEdge(self, edge: list[int]) -> None:
        u, v, w = edge
        self.g[u].append((v, w))

    def shortestPath(self, node1: int, node2: int) -> int:
        dist = [float("inf")] * self.n
        dist[node1] = 0
        pq: list[tuple[int, int]] = [(0, node1)]
        while pq:
            d, u = heapq.heappop(pq)
            if u == node2:
                return d
            if d > dist[u]:
                continue
            for v, w in self.g[u]:
                nd = d + w
                if nd < dist[v]:
                    dist[v] = nd
                    heapq.heappush(pq, (nd, v))
        return -1


if __name__ == "__main__":
    test_cases = [
        (
            4,
            [[0, 2, 5], [0, 1, 2], [1, 2, 1], [3, 0, 3]],
            [
                ("shortestPath", (3, 2), 6),
                ("shortestPath", (0, 3), -1),
                ("addEdge", ([1, 3, 4],), None),
                ("shortestPath", (0, 3), 6),
            ],
        ),
    ]
    for idx, (n, edges, ops) in enumerate(test_cases):
        graph = Graph(n, edges)
        for op, args, expected in ops:
            if op == "shortestPath":
                result = graph.shortestPath(*args)
                assert (
                    result == expected
                ), f"Case {idx} failed: expected {expected}, got {result}"
            else:
                graph.addEdge(*args)
    print("All tests passed!")
