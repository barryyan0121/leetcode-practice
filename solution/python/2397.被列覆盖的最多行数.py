"""2397. 被列覆盖的最多行数"""

from itertools import combinations


class Solution:
    def maximumRows(self, matrix: list[list[int]], numSelect: int) -> int:
        n = len(matrix[0])
        row_masks = [sum(bit << j for j, bit in enumerate(row)) for row in matrix]
        ans = 0
        for cols in combinations(range(n), numSelect):
            mask = sum(1 << c for c in cols)
            covered = sum((rm & mask) == rm for rm in row_masks)
            if covered > ans:
                ans = covered
        return ans


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([[0, 0, 0], [1, 0, 1], [0, 1, 1], [0, 0, 1]], 2, 3),
        ([[1], [0]], 1, 2),
    ]
    for i, (matrix, num_select, expected) in enumerate(test_cases):
        result = sol.maximumRows(matrix, num_select)
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
