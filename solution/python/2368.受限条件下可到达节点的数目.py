"""2368. 受限条件下可到达节点的数目"""


class Solution:
    def reachableNodes(
        self, n: int, edges: list[list[int]], restricted: list[int]
    ) -> int:
        blocked = set(restricted)
        adj: list[list[int]] = [[] for _ in range(n)]
        for u, v in edges:
            if u not in blocked and v not in blocked:
                adj[u].append(v)
                adj[v].append(u)

        visited = [False] * n
        visited[0] = True
        stack = [0]
        count = 0
        while stack:
            u = stack.pop()
            count += 1
            for v in adj[u]:
                if not visited[v]:
                    visited[v] = True
                    stack.append(v)
        return count


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        (7, [[0, 1], [1, 2], [3, 1], [4, 0], [0, 5], [5, 6]], [4, 5], 4),
        (7, [[0, 1], [0, 2], [0, 5], [0, 4], [3, 2], [6, 5]], [4, 2, 1], 3),
    ]
    for i, (n, edges, restricted, expected) in enumerate(test_cases):
        result = sol.reachableNodes(n, edges, restricted)
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
