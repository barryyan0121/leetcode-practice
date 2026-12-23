"""2596. 检查骑士巡视方案"""


class Solution:
    def checkValidGrid(self, grid: list[list[int]]) -> bool:
        if grid[0][0] != 0:
            return False
        n = len(grid)
        pos = [(0, 0)] * (n * n)
        for i in range(n):
            for j in range(n):
                pos[grid[i][j]] = (i, j)
        for k in range(1, n * n):
            dr = abs(pos[k][0] - pos[k - 1][0])
            dc = abs(pos[k][1] - pos[k - 1][1])
            if (dr, dc) not in ((1, 2), (2, 1)):
                return False
        return True


if __name__ == "__main__":
    solution = Solution()
    test_cases = [
        (
            [
                [0, 11, 16, 5, 20],
                [17, 4, 19, 10, 15],
                [12, 1, 8, 21, 6],
                [3, 18, 23, 14, 9],
                [24, 13, 2, 7, 22],
            ],
            True,
        ),
        ([[0, 3, 6], [5, 8, 1], [2, 7, 4]], False),
    ]
    for idx, (grid, expected) in enumerate(test_cases):
        result = solution.checkValidGrid(grid)
        assert (
            result == expected
        ), f"Case {idx} failed: expected {expected}, got {result}"
    print("All tests passed!")
