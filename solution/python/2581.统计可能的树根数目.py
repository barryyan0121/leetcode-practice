"""2581. 统计可能的树根数目"""

from collections import deque


class Solution:
    def rootCount(
        self, edges: list[list[int]], guesses: list[list[int]], k: int
    ) -> int:
        n = len(edges) + 1
        g: list[list[int]] = [[] for _ in range(n)]
        for u, v in edges:
            g[u].append(v)
            g[v].append(u)

        guess_set = {(u, v) for u, v in guesses}
        parent = [-1] * n
        order = [0]
        q = deque([0])
        cnt0 = 0
        while q:
            u = q.popleft()
            for v in g[u]:
                if v != parent[u]:
                    parent[v] = u
                    if (u, v) in guess_set:
                        cnt0 += 1
                    order.append(v)
                    q.append(v)

        ans = 0
        score = [0] * n
        score[0] = cnt0
        for u in order:
            if score[u] >= k:
                ans += 1
            for v in g[u]:
                if v != parent[u]:
                    score[v] = (
                        score[u] - ((u, v) in guess_set) + ((v, u) in guess_set)
                    )
        return ans


if __name__ == "__main__":
    solution = Solution()
    test_cases = [
        (
            [[0, 1], [1, 2], [1, 3], [4, 2]],
            [[1, 3], [0, 1], [1, 0], [2, 4]],
            3,
            3,
        ),
        (
            [[0, 1], [1, 2], [2, 3], [3, 4]],
            [[1, 0], [3, 4], [2, 1], [3, 2]],
            1,
            5,
        ),
    ]
    for idx, (edges, guesses, k, expected) in enumerate(test_cases):
        result = solution.rootCount(edges, guesses, k)
        assert result == expected, f"Case {idx} failed: expected {expected}, got {result}"
    print("All tests passed!")
