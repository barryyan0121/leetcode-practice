"""2352. 相等行列对"""

from collections import Counter


class Solution:
    def equalPairs(self, grid: list[list[int]]) -> int:
        row_cnt = Counter(tuple(row) for row in grid)
        return sum(row_cnt[col] for col in zip(*grid))


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([[3, 2, 1], [1, 7, 6], [2, 7, 7]], 1),
        ([[3, 1, 2, 2], [1, 4, 4, 5], [2, 4, 2, 2], [2, 4, 2, 2]], 3),
    ]
    for i, (grid, expected) in enumerate(test_cases):
        result = sol.equalPairs(grid)
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
