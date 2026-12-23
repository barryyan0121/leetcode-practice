"""2617. 网格图中最少访问的格子数"""

import heapq


class Solution:
    def minimumVisitedCells(self, grid: list[list[int]]) -> int:
        m, n = len(grid), len(grid[0])
        col_heaps: list[list[tuple[int, int]]] = [[] for _ in range(n)]
        ans = -1
        for i in range(m):
            row_heap: list[tuple[int, int]] = []
            for j in range(n):
                while row_heap and row_heap[0][1] < j:
                    heapq.heappop(row_heap)
                ch = col_heaps[j]
                while ch and ch[0][1] < i:
                    heapq.heappop(ch)

                if i == 0 and j == 0:
                    d = 1
                else:
                    d = float("inf")
                    if row_heap:
                        d = min(d, row_heap[0][0] + 1)
                    if ch:
                        d = min(d, ch[0][0] + 1)

                if i == m - 1 and j == n - 1:
                    ans = -1 if d == float("inf") else int(d)

                if d != float("inf") and grid[i][j] > 0:
                    step = grid[i][j]
                    heapq.heappush(row_heap, (int(d), j + step))
                    heapq.heappush(ch, (int(d), i + step))
        return ans


if __name__ == "__main__":
    solution = Solution()
    test_cases = [
        ([[3, 4, 2, 1], [4, 2, 3, 1], [2, 1, 0, 0], [2, 4, 0, 0]], 4),
        ([[3, 4, 2, 1], [4, 2, 1, 1], [2, 1, 1, 0], [3, 4, 1, 0]], 3),
        ([[2, 1, 0], [1, 0, 0]], -1),
    ]
    for idx, (grid, expected) in enumerate(test_cases):
        result = solution.minimumVisitedCells(grid)
        assert (
            result == expected
        ), f"Case {idx} failed: expected {expected}, got {result}"
    print("All tests passed!")
