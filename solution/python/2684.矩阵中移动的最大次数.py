"""2684. 矩阵中移动的最大次数"""


class Solution:
    def maxMoves(self, grid: list[list[int]]) -> int:
        m, n = len(grid), len(grid[0])
        reachable = set(range(m))
        for j in range(n - 1):
            nxt: set[int] = set()
            for i in reachable:
                for ni in (i - 1, i, i + 1):
                    if 0 <= ni < m and grid[ni][j + 1] > grid[i][j]:
                        nxt.add(ni)
            if not nxt:
                return j
            reachable = nxt
        return n - 1


if __name__ == "__main__":
    solution = Solution()
    test_cases = [
        ([[2, 4, 3, 5], [5, 4, 9, 3], [3, 4, 2, 11], [10, 9, 13, 15]], 3),
        ([[3, 2, 4], [2, 1, 9], [1, 1, 7]], 0),
    ]
    for idx, (grid, expected) in enumerate(test_cases):
        result = solution.maxMoves(grid)
        assert (
            result == expected
        ), f"Case {idx} failed: expected {expected}, got {result}"
    print("All tests passed!")
