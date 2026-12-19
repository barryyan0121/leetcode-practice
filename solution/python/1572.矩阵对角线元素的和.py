"""1572. 矩阵对角线元素的和"""


class Solution:
    def diagonalSum(self, mat: list[list[int]]) -> int:
        n = len(mat)
        total = sum(mat[i][i] + mat[i][n - 1 - i] for i in range(n))
        if n % 2 == 1:
            total -= mat[n // 2][n // 2]
        return total


if __name__ == "__main__":
    test_cases = [
        ([[1, 2, 3], [4, 5, 6], [7, 8, 9]], 25),
        ([[1, 1, 1, 1], [1, 1, 1, 1], [1, 1, 1, 1], [1, 1, 1, 1]], 8),
        ([[5]], 5),
    ]
    for _, (mat, expected) in enumerate(test_cases):
        assert Solution().diagonalSum(mat) == expected
