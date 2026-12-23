"""2846. 边权重均等查询"""

from collections import deque


class Solution:
    def minOperationsQueries(
        self, n: int, edges: list[list[int]], queries: list[list[int]]
    ) -> list[int]:
        g: list[list[tuple[int, int]]] = [[] for _ in range(n)]
        for u, v, w in edges:
            g[u].append((v, w - 1))
            g[v].append((u, w - 1))

        m = n.bit_length()
        pa = [[-1] * n for _ in range(m)]
        cnt = [[0] * 26 for _ in range(n)]
        depth = [0] * n

        q = deque([0])
        visited = [False] * n
        visited[0] = True
        while q:
            u = q.popleft()
            for v, w in g[u]:
                if not visited[v]:
                    visited[v] = True
                    pa[0][v] = u
                    depth[v] = depth[u] + 1
                    cnt[v] = cnt[u][:]
                    cnt[v][w] += 1
                    q.append(v)

        for k in range(1, m):
            for i in range(n):
                p = pa[k - 1][i]
                if p != -1:
                    pa[k][i] = pa[k - 1][p]

        def lca(u: int, v: int) -> int:
            if depth[u] < depth[v]:
                u, v = v, u
            diff = depth[u] - depth[v]
            for k in range(m):
                if (diff >> k) & 1:
                    u = pa[k][u]
            if u == v:
                return u
            for k in range(m - 1, -1, -1):
                if pa[k][u] != pa[k][v]:
                    u = pa[k][u]
                    v = pa[k][v]
            return pa[0][u]

        ans: list[int] = []
        for u, v in queries:
            anc = lca(u, v)
            path_len = depth[u] + depth[v] - 2 * depth[anc]
            max_w = max(cnt[u][w] + cnt[v][w] - 2 * cnt[anc][w] for w in range(26))
            ans.append(path_len - max_w)
        return ans


if __name__ == "__main__":
    solution = Solution()
    test_cases = [
        (
            7,
            [[0, 1, 1], [1, 2, 1], [2, 3, 1], [3, 4, 2], [4, 5, 2], [5, 6, 2]],
            [[0, 3], [3, 6], [2, 6], [0, 6]],
            [0, 0, 1, 3],
        ),
        (
            8,
            [
                [1, 2, 6],
                [1, 3, 4],
                [2, 4, 6],
                [2, 5, 3],
                [3, 6, 6],
                [3, 0, 8],
                [7, 0, 2],
            ],
            [[4, 6], [0, 4], [6, 5], [7, 4]],
            [1, 2, 2, 3],
        ),
    ]
    for idx, (n, edges, queries, expected) in enumerate(test_cases):
        result = solution.minOperationsQueries(n, edges, queries)
        assert (
            result == expected
        ), f"Case {idx} failed: expected {expected}, got {result}"
    print("All tests passed!")
