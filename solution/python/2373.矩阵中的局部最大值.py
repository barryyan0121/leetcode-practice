"""2373. 矩阵中的局部最大值"""


class Solution:
    def largestLocal(self, grid: list[list[int]]) -> list[list[int]]:
        n = len(grid)
        return [
            [
                max(grid[r][c] for r in range(i, i + 3) for c in range(j, j + 3))
                for j in range(n - 2)
            ]
            for i in range(n - 2)
        ]


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([[9, 9, 8, 1], [5, 6, 2, 6], [8, 2, 6, 4], [6, 2, 2, 2]], [[9, 9], [8, 6]]),
        (
            [
                [1, 1, 1, 1, 1],
                [1, 1, 1, 1, 1],
                [1, 1, 2, 1, 1],
                [1, 1, 1, 1, 1],
                [1, 1, 1, 1, 1],
            ],
            [[2, 2, 2], [2, 2, 2], [2, 2, 2]],
        ),
    ]
    for i, (grid, expected) in enumerate(test_cases):
        result = sol.largestLocal(grid)
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
