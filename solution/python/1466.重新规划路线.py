"""1466. 重新规划路线"""

from collections import deque


class Solution:
    def minReorder(self, n: int, connections: list[list[int]]) -> int:
        graph: list[list[tuple[int, int]]] = [[] for _ in range(n)]
        for u, v in connections:
            graph[u].append((v, 1))
            graph[v].append((u, 0))

        visited = [False] * n
        visited[0] = True
        dq = deque([0])
        changes = 0
        while dq:
            u = dq.popleft()
            for v, cost in graph[u]:
                if not visited[v]:
                    visited[v] = True
                    changes += cost
                    dq.append(v)
        return changes


if __name__ == "__main__":
    test_cases = [
        ((6, [[0, 1], [1, 3], [2, 3], [4, 0], [4, 5]]), 3),
        ((5, [[1, 0], [1, 2], [3, 2], [3, 4]]), 2),
        ((3, [[1, 0], [2, 0]]), 0),
    ]
    for _, (args, expected) in enumerate(test_cases):
        assert Solution().minReorder(*args) == expected
