"""3710. 最大划分因子"""

from collections import deque


class Solution:
    def maxPartitionFactor(self, points: list[list[int]]) -> int:
        n = len(points)
        if n <= 2:
            return 0

        dist = [[0] * n for _ in range(n)]
        max_d = 0
        for i in range(n):
            xi, yi = points[i]
            for j in range(i + 1, n):
                d = abs(xi - points[j][0]) + abs(yi - points[j][1])
                dist[i][j] = dist[j][i] = d
                if d > max_d:
                    max_d = d

        def can(limit: int) -> bool:
            color = [-1] * n
            for start in range(n):
                if color[start] != -1:
                    continue
                color[start] = 0
                q = deque([start])
                while q:
                    u = q.popleft()
                    cu = color[u]
                    row = dist[u]
                    for v in range(n):
                        if v != u and row[v] < limit:
                            if color[v] == -1:
                                color[v] = 1 - cu
                                q.append(v)
                            elif color[v] == cu:
                                return False
            return True

        lo, hi = 0, max_d
        while lo < hi:
            mid = (lo + hi + 1) // 2
            if can(mid):
                lo = mid
            else:
                hi = mid - 1
        return lo


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([[0, 0], [0, 2], [2, 0], [2, 2]], 4),
        ([[0, 0], [0, 1], [10, 0]], 11),
        ([[0, 0], [5, 5]], 0),
    ]
    for i, (points, expected) in enumerate(test_cases):
        result = sol.maxPartitionFactor(points)
        assert result == expected, f"Case {i} failed: expected {expected}, got {result}"
    print(f"All {len(test_cases)} test cases passed!")
