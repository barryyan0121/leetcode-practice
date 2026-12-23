"""3546. 等和矩阵分割 I"""


class Solution:
    def canPartitionGrid(self, grid: list[list[int]]) -> bool:
        total = sum(sum(row) for row in grid)
        if total % 2 != 0:
            return False
        half = total // 2

        acc = 0
        for row in grid[:-1]:
            acc += sum(row)
            if acc == half:
                return True

        acc = 0
        for col in list(zip(*grid))[:-1]:
            acc += sum(col)
            if acc == half:
                return True

        return False


if __name__ == "__main__":
    solution = Solution()
    test_cases = [
        ([[1, 4], [2, 3]], True),
        ([[1, 3], [2, 4]], False),
    ]
    for idx, (grid, expected) in enumerate(test_cases):
        result = solution.canPartitionGrid(grid)
        assert (
            result == expected
        ), f"Case {idx} failed: expected {expected}, got {result}"
    print("All tests passed!")
