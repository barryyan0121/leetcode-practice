"""2050. 并行课程 III"""

from collections import deque


class Solution:
    def minimumTime(self, n: int, relations: list[list[int]], time: list[int]) -> int:
        adj: list[list[int]] = [[] for _ in range(n + 1)]
        indeg = [0] * (n + 1)
        for u, v in relations:
            adj[u].append(v)
            indeg[v] += 1

        finish = [0] * (n + 1)
        q: deque[int] = deque()
        for i in range(1, n + 1):
            if indeg[i] == 0:
                finish[i] = time[i - 1]
                q.append(i)

        while q:
            u = q.popleft()
            for v in adj[u]:
                if finish[u] + time[v - 1] > finish[v]:
                    finish[v] = finish[u] + time[v - 1]
                indeg[v] -= 1
                if indeg[v] == 0:
                    q.append(v)
        return max(finish)


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        (3, [[1, 3], [2, 3]], [3, 2, 5], 8),
        (5, [[1, 5], [2, 5], [3, 5], [3, 4], [4, 5]], [1, 2, 3, 4, 5], 12),
    ]
    for i, (n, relations, time, expected) in enumerate(test_cases):
        result = sol.minimumTime(n, relations, time)
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
