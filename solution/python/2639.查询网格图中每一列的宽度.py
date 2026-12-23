"""2639. 查询网格图中每一列的宽度"""


class Solution:
    def findColumnWidth(self, grid: list[list[int]]) -> list[int]:
        return [max(len(str(x)) for x in col) for col in zip(*grid)]


if __name__ == "__main__":
    solution = Solution()
    test_cases = [
        ([[1], [22], [333]], [3]),
        ([[-15, 1, 3], [15, 7, 12], [5, 6, -2]], [3, 1, 2]),
    ]
    for idx, (grid, expected) in enumerate(test_cases):
        result = solution.findColumnWidth(grid)
        assert (
            result == expected
        ), f"Case {idx} failed: expected {expected}, got {result}"
    print("All tests passed!")
