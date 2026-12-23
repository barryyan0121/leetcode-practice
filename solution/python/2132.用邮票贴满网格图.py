"""2132. 用邮票贴满网格图"""


class Solution:
    def possibleToStamp(
        self, grid: list[list[int]], stampHeight: int, stampWidth: int
    ) -> bool:
        m, n = len(grid), len(grid[0])
        pre = [[0] * (n + 1) for _ in range(m + 1)]
        for i in range(m):
            for j in range(n):
                pre[i + 1][j + 1] = (
                    pre[i][j + 1] + pre[i + 1][j] - pre[i][j] + grid[i][j]
                )

        diff = [[0] * (n + 2) for _ in range(m + 2)]
        for i in range(m - stampHeight + 1):
            for j in range(n - stampWidth + 1):
                x2, y2 = i + stampHeight, j + stampWidth
                if pre[x2][y2] - pre[i][y2] - pre[x2][j] + pre[i][j] == 0:
                    diff[i + 1][j + 1] += 1
                    diff[i + 1][y2 + 1] -= 1
                    diff[x2 + 1][j + 1] -= 1
                    diff[x2 + 1][y2 + 1] += 1

        for i in range(1, m + 1):
            for j in range(1, n + 1):
                diff[i][j] += diff[i - 1][j] + diff[i][j - 1] - diff[i - 1][j - 1]
                if grid[i - 1][j - 1] == 0 and diff[i][j] == 0:
                    return False
        return True


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        (
            [[1, 0, 0, 0], [1, 0, 0, 0], [1, 0, 0, 0], [1, 0, 0, 0], [1, 0, 0, 0]],
            4,
            3,
            True,
        ),
        ([[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]], 2, 2, False),
    ]
    for i, (grid, h, w, expected) in enumerate(test_cases):
        result = sol.possibleToStamp(grid, h, w)
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
