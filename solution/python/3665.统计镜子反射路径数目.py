"""3665. 统计镜子反射路径数目"""


class Solution:
    def uniquePaths(self, grid: list[list[int]]) -> int:
        mod = 10**9 + 7
        m, n = len(grid), len(grid[0])
        # dp_right[j]: paths starting at (i, j) entering from the left (moving right)
        # dp_down[j]: paths starting at (i, j) entering from above (moving down)
        next_right = [0] * (n + 1)
        next_down = [0] * (n + 1)

        for i in range(m - 1, -1, -1):
            cur_right = [0] * (n + 1)
            cur_down = [0] * (n + 1)
            for j in range(n - 1, -1, -1):
                if i == m - 1 and j == n - 1:
                    cur_right[j] = 1
                    cur_down[j] = 1
                elif grid[i][j] == 1:
                    cur_right[j] = next_down[j]
                    cur_down[j] = cur_right[j + 1]
                else:
                    ways = (cur_right[j + 1] + next_down[j]) % mod
                    cur_right[j] = ways
                    cur_down[j] = ways
            next_right = cur_right
            next_down = cur_down

        return next_right[0]


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([[0, 1, 0], [0, 0, 1], [1, 0, 0]], 5),
        ([[0, 0], [0, 0]], 2),
        ([[0, 1, 1], [1, 1, 0]], 1),
    ]
    for i, (grid, expected) in enumerate(test_cases):
        result = sol.uniquePaths(grid)
        assert result == expected, f"Case {i} failed: expected {expected}, got {result}"
    print(f"All {len(test_cases)} test cases passed!")
