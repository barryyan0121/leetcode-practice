"""2192. 有向无环图中一个节点的所有祖先"""


class Solution:
    def getAncestors(self, n: int, edges: list[list[int]]) -> list[list[int]]:
        adj: list[list[int]] = [[] for _ in range(n)]
        for u, v in edges:
            adj[u].append(v)

        ans: list[list[int]] = [[] for _ in range(n)]
        for start in range(n):
            visited = [False] * n
            stack = list(adj[start])
            for nxt in stack:
                visited[nxt] = True
            while stack:
                u = stack.pop()
                ans[u].append(start)
                for v in adj[u]:
                    if not visited[v]:
                        visited[v] = True
                        stack.append(v)
        return ans


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        (
            8,
            [[0, 3], [0, 4], [1, 3], [2, 4], [2, 7], [3, 5], [3, 6], [3, 7], [4, 6]],
            [[], [], [], [0, 1], [0, 2], [0, 1, 3], [0, 1, 2, 3, 4], [0, 1, 2, 3]],
        ),
        (
            5,
            [
                [0, 1],
                [0, 2],
                [0, 3],
                [0, 4],
                [1, 2],
                [1, 3],
                [1, 4],
                [2, 3],
                [2, 4],
                [3, 4],
            ],
            [[], [0], [0, 1], [0, 1, 2], [0, 1, 2, 3]],
        ),
    ]
    for i, (n, edges, expected) in enumerate(test_cases):
        result = sol.getAncestors(n, edges)
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
