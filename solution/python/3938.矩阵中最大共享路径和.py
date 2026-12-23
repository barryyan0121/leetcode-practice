"""3938. 矩阵中最大共享路径和"""


class Solution:
    def maxScore(self, grid: list[list[int]]) -> int:
        m = len(grid)
        n = len(grid[0])
        ans = -(10**18)

        def max_subarray_len2(arr: list[int]) -> int:
            best = -(10**18)
            prev_best = arr[0]
            for i in range(1, len(arr)):
                cur = prev_best + arr[i]
                if cur > best:
                    best = cur
                prev_best = max(arr[i], cur)
            return best

        for r in range(m):
            ans = max(ans, max_subarray_len2(grid[r]))

        for c in range(n):
            col = [grid[r][c] for r in range(m)]
            ans = max(ans, max_subarray_len2(col))

        for r in range(1, m - 1):
            for c in range(1, n - 1):
                if grid[r][c] > ans:
                    ans = grid[r][c]

        return ans


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        (
            [
                [1, 2, 0, -3],
                [1, -2, 1, 0],
                [-4, 2, -1, 3],
                [3, -3, 3, -2],
                [-1, -5, 0, 1],
            ],
            4,
        ),
        ([[4, -2, -3], [-1, -3, -1], [-4, 2, -1]], 3),
    ]
    for idx, (grid, expected) in enumerate(test_cases):
        result = sol.maxScore(grid)
        assert (
            result == expected
        ), f"Case {idx} failed: got {result}, expected {expected}"
    print("All test cases passed!")
