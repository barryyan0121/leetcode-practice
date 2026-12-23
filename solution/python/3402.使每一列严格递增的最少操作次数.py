"""3402. 使每一列严格递增的最少操作次数"""


class Solution:
    def minimumOperations(self, grid: list[list[int]]) -> int:
        m, n = len(grid), len(grid[0])
        ans = 0
        for j in range(n):
            prev = grid[0][j]
            for i in range(1, m):
                if grid[i][j] <= prev:
                    ans += prev + 1 - grid[i][j]
                    prev += 1
                else:
                    prev = grid[i][j]
        return ans


if __name__ == "__main__":
    solution = Solution()
    test_cases = [
        ([[3, 2], [1, 3], [3, 4], [0, 1]], 15),
        ([[3, 2, 1], [2, 1, 0], [1, 2, 3]], 12),
    ]
    for idx, (grid, expected) in enumerate(test_cases):
        result = solution.minimumOperations(grid)
        assert (
            result == expected
        ), f"Case {idx} failed: expected {expected}, got {result}"
    print("All tests passed!")
