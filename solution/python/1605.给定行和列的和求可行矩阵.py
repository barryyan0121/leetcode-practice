"""1605. 给定行和列的和求可行矩阵"""


class Solution:
    def restoreMatrix(self, rowSum: list[int], colSum: list[int]) -> list[list[int]]:
        rows, cols = len(rowSum), len(colSum)
        r_rem = list(rowSum)
        c_rem = list(colSum)
        mat = [[0] * cols for _ in range(rows)]

        i = j = 0
        while i < rows and j < cols:
            val = min(r_rem[i], c_rem[j])
            mat[i][j] = val
            r_rem[i] -= val
            c_rem[j] -= val
            if r_rem[i] == 0:
                i += 1
            if c_rem[j] == 0:
                j += 1
        return mat


if __name__ == "__main__":
    test_cases = [
        (([3, 8], [4, 7]), True),
        (([5, 7, 10], [8, 6, 8]), True),
    ]
    for _, ((row_sum, col_sum), expected) in enumerate(test_cases):
        mat = Solution().restoreMatrix(row_sum, col_sum)
        row_ok = [sum(r) for r in mat] == row_sum
        col_ok = [
            sum(mat[r][c] for r in range(len(mat))) for c in range(len(col_sum))
        ] == col_sum
        non_neg = all(val >= 0 for r in mat for val in r)
        assert (row_ok and col_ok and non_neg) == expected
