"""2319. 判断矩阵是否是一个 X 矩阵"""


class Solution:
    def checkXMatrix(self, grid: list[list[int]]) -> bool:
        n = len(grid)
        for i in range(n):
            for j in range(n):
                if i == j or i + j == n - 1:
                    if grid[i][j] == 0:
                        return False
                elif grid[i][j] != 0:
                    return False
        return True


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([[2, 0, 0, 1], [0, 3, 1, 0], [0, 5, 2, 0], [4, 0, 0, 2]], True),
        ([[5, 7, 0], [0, 3, 1], [0, 5, 0]], False),
    ]
    for i, (grid, expected) in enumerate(test_cases):
        result = sol.checkXMatrix(grid)
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
