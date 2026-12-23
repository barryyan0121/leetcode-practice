"""1901. 寻找峰值 II"""


class Solution:
    def findPeakGrid(self, mat: list[list[int]]) -> list[int]:
        lo, hi = 0, len(mat) - 1
        while lo < hi:
            mid = (lo + hi) // 2
            col = mat[mid].index(max(mat[mid]))
            if mat[mid][col] > mat[mid + 1][col]:
                hi = mid
            else:
                lo = mid + 1
        col = mat[lo].index(max(mat[lo]))
        return [lo, col]


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([[1, 4], [3, 2]],),
        ([[10, 20, 15], [21, 30, 14], [7, 16, 32]],),
    ]
    for i, (mat,) in enumerate(test_cases):
        r, c = sol.findPeakGrid(mat)
        m, n = len(mat), len(mat[0])
        val = mat[r][c]
        for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):
            nr, nc = r + dr, c + dc
            if 0 <= nr < m and 0 <= nc < n:
                assert (
                    val > mat[nr][nc]
                ), f"Test case {i} failed: ({r},{c}) is not a peak"
    print("All test cases passed!")
