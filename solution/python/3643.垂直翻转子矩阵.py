"""3643. 垂直翻转子矩阵"""


class Solution:
    def reverseSubmatrix(
        self, grid: list[list[int]], x: int, y: int, k: int
    ) -> list[list[int]]:
        top, bot = x, x + k - 1
        while top < bot:
            for c in range(y, y + k):
                grid[top][c], grid[bot][c] = grid[bot][c], grid[top][c]
            top += 1
            bot -= 1
        return grid


if __name__ == "__main__":
    solution = Solution()
    test_cases = [
        (
            [[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12], [13, 14, 15, 16]],
            1,
            0,
            3,
            [[1, 2, 3, 4], [13, 14, 15, 8], [9, 10, 11, 12], [5, 6, 7, 16]],
        ),
        (
            [[3, 4, 2, 3], [2, 3, 4, 2]],
            0,
            2,
            2,
            [[3, 4, 4, 2], [2, 3, 2, 3]],
        ),
    ]
    for idx, (grid, x, y, k, expected) in enumerate(test_cases):
        result = solution.reverseSubmatrix([r[:] for r in grid], x, y, k)
        assert (
            result == expected
        ), f"Case {idx} failed: expected {expected}, got {result}"
    print("All tests passed!")
