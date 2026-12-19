"""1617. 统计子树中城市之间最大距离"""

from collections import deque


class Solution:
    def countSubgraphsForEachDiameter(
        self, n: int, edges: list[list[int]]
    ) -> list[int]:
        graph: list[list[int]] = [[] for _ in range(n)]
        for u, v in edges:
            graph[u - 1].append(v - 1)
            graph[v - 1].append(u - 1)

        def bfs(start: int, mask: int) -> tuple[int, int, int]:
            dist = {start: 0}
            dq = deque([start])
            farthest = start
            while dq:
                u = dq.popleft()
                if dist[u] > dist[farthest]:
                    farthest = u
                for v in graph[u]:
                    if (mask & (1 << v)) and v not in dist:
                        dist[v] = dist[u] + 1
                        dq.append(v)
            return farthest, dist[farthest], len(dist)

        ans = [0] * (n - 1)
        for mask in range(1, 1 << n):
            cnt = mask.bit_count()
            if cnt < 2:
                continue
            start = (mask & -mask).bit_length() - 1
            far1, _, seen = bfs(start, mask)
            if seen != cnt:
                continue
            _, diam, _ = bfs(far1, mask)
            ans[diam - 1] += 1

        return ans


if __name__ == "__main__":
    test_cases = [
        ((4, [[1, 2], [2, 3], [2, 4]]), [3, 4, 0]),
        ((2, [[1, 2]]), [1]),
        ((3, [[1, 2], [2, 3]]), [2, 1]),
    ]
    for _, (args, expected) in enumerate(test_cases):
        assert Solution().countSubgraphsForEachDiameter(*args) == expected
