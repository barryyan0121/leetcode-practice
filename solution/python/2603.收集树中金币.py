"""2603. 收集树中金币"""

from collections import deque


class Solution:
    def collectTheCoins(self, coins: list[int], edges: list[list[int]]) -> int:
        n = len(coins)
        g: list[list[int]] = [[] for _ in range(n)]
        deg = [0] * n
        for u, v in edges:
            g[u].append(v)
            g[v].append(u)
            deg[u] += 1
            deg[v] += 1

        left_edges = n - 1
        # Step 1: Prune all leaves without coins
        q = deque(i for i in range(n) if deg[i] == 1 and coins[i] == 0)
        while q:
            u = q.popleft()
            deg[u] -= 1
            for v in g[u]:
                if deg[v] > 0:
                    deg[v] -= 1
                    left_edges -= 1
                    if deg[v] == 1 and coins[v] == 0:
                        q.append(v)

        # Step 2: Trim 2 layers of remaining leaves (all have coins)
        q = deque(i for i in range(n) if deg[i] == 1)
        for _ in range(2):
            for _ in range(len(q)):
                u = q.popleft()
                deg[u] -= 1
                for v in g[u]:
                    if deg[v] > 0:
                        deg[v] -= 1
                        left_edges -= 1
                        if deg[v] == 1:
                            q.append(v)

        return max(0, left_edges * 2)


if __name__ == "__main__":
    solution = Solution()
    test_cases = [
        ([1, 0, 0, 0, 0, 1], [[0, 1], [1, 2], [2, 3], [3, 4], [4, 5]], 2),
        (
            [0, 0, 0, 1, 1, 0, 0, 1],
            [[0, 1], [0, 2], [1, 3], [1, 4], [2, 5], [5, 6], [5, 7]],
            2,
        ),
    ]
    for idx, (coins, edges, expected) in enumerate(test_cases):
        result = solution.collectTheCoins(coins, edges)
        assert (
            result == expected
        ), f"Case {idx} failed: expected {expected}, got {result}"
    print("All tests passed!")
