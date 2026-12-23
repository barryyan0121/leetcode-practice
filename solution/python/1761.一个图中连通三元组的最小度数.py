"""1761. 一个图中连通三元组的最小度数"""


class Solution:
    def minTrioDegree(self, n: int, edges: list[list[int]]) -> int:
        adj: list[set[int]] = [set() for _ in range(n + 1)]
        for u, v in edges:
            adj[u].add(v)
            adj[v].add(u)

        deg = [len(adj[i]) for i in range(n + 1)]
        # Direct edges from lower degree (tie-break by smaller id) to higher
        directed: list[list[int]] = [[] for _ in range(n + 1)]
        for u, v in edges:
            if (deg[u], u) < (deg[v], v):
                directed[u].append(v)
            else:
                directed[v].append(u)

        ans = float("inf")
        for u in range(1, n + 1):
            for v in directed[u]:
                for w in directed[v]:
                    if w in adj[u]:
                        d = deg[u] + deg[v] + deg[w] - 6
                        if d < ans:
                            ans = d
        return -1 if ans == float("inf") else int(ans)


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        (6, [[1, 2], [1, 3], [3, 2], [4, 1], [5, 2], [3, 6]], 3),
        (7, [[1, 3], [4, 1], [4, 3], [2, 5], [5, 6], [6, 7], [7, 5], [2, 6]], 0),
    ]
    for i, (n, edges, expected) in enumerate(test_cases):
        result = sol.minTrioDegree(n, edges)
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
