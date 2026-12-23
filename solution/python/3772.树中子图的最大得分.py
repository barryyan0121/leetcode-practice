"""3772. 树中子图的最大得分"""


class Solution:
    def maxSubgraphScore(
        self, n: int, edges: list[list[int]], good: list[int]
    ) -> list[int]:
        adj: list[list[int]] = [[] for _ in range(n)]
        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)

        val = [1 if g == 1 else -1 for g in good]
        parent = [-1] * n
        order = [0]
        for u in order:
            p = parent[u]
            for v in adj[u]:
                if v != p:
                    parent[v] = u
                    order.append(v)

        down = val[:]
        for u in reversed(order):
            p = parent[u]
            if p != -1 and down[u] > 0:
                down[p] += down[u]

        up = [0] * n
        for u in order:
            p = parent[u]
            total_u = down[u] + up[u]
            for v in adj[u]:
                if v != p:
                    contrib = down[v] if down[v] > 0 else 0
                    from_u = total_u - contrib
                    if from_u > 0:
                        up[v] = from_u

        return [down[i] + up[i] for i in range(n)]


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        (3, [[0, 1], [1, 2]], [1, 0, 1], [1, 1, 1]),
        (5, [[1, 0], [1, 2], [1, 3], [3, 4]], [0, 1, 0, 1, 1], [2, 3, 2, 3, 3]),
        (2, [[0, 1]], [0, 0], [-1, -1]),
    ]
    for idx, (n, edges, good, expected) in enumerate(test_cases):
        result = sol.maxSubgraphScore(n, edges, good)
        assert (
            result == expected
        ), f"Case {idx} failed: got {result}, expected {expected}"
    print("All test cases passed!")
