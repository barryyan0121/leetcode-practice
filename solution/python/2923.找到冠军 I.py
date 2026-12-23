"""2923. 找到冠军 I"""


class Solution:
    def findChampion(self, grid: list[list[int]]) -> int:
        n = len(grid)
        for i, row in enumerate(grid):
            if sum(row) == n - 1:
                return i
        return -1


if __name__ == "__main__":
    solution = Solution()
    test_cases = [
        ([[0, 1], [0, 0]], 0),
        ([[0, 0, 1], [1, 0, 1], [0, 0, 0]], 1),
    ]
    for idx, (grid, expected) in enumerate(test_cases):
        result = solution.findChampion(grid)
        assert (
            result == expected
        ), f"Case {idx} failed: expected {expected}, got {result}"
    print("All tests passed!")
