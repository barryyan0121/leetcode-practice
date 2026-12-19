"""1289. 下降路径最小和 II"""


class Solution:
    def minFallingPathSum(self, grid: list[list[int]]) -> int:
        n = len(grid)
        if n == 1:
            return grid[0][0]

        first_min = second_min = 0
        first_idx = -1

        for row in grid:
            cur_first_min = cur_second_min = 10**18
            cur_first_idx = -1
            for j in range(n):
                val = row[j] + (second_min if j == first_idx else first_min)
                if val < cur_first_min:
                    cur_second_min = cur_first_min
                    cur_first_min = val
                    cur_first_idx = j
                elif val < cur_second_min:
                    cur_second_min = val
            first_min, second_min, first_idx = (
                cur_first_min,
                cur_second_min,
                cur_first_idx,
            )

        return first_min


if __name__ == "__main__":
    test_cases = [
        ([[1, 2, 3], [4, 5, 6], [7, 8, 9]], 13),
        ([[7]], 7),
    ]
    for _, (grid, expected) in enumerate(test_cases):
        assert Solution().minFallingPathSum(grid) == expected
