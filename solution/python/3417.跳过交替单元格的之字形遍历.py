"""3417. 跳过交替单元格的之字形遍历"""


class Solution:
    def zigzagTraversal(self, grid: list[list[int]]) -> list[int]:
        ans: list[int] = []
        take = True
        for i, row in enumerate(grid):
            seq = row if i % 2 == 0 else row[::-1]
            for val in seq:
                if take:
                    ans.append(val)
                take = not take
        return ans


if __name__ == "__main__":
    solution = Solution()
    test_cases = [
        ([[1, 2], [3, 4]], [1, 4]),
        ([[2, 1], [2, 1], [2, 1]], [2, 1, 2]),
        ([[1, 2, 3], [4, 5, 6], [7, 8, 9]], [1, 3, 5, 7, 9]),
    ]
    for idx, (grid, expected) in enumerate(test_cases):
        result = solution.zigzagTraversal(grid)
        assert (
            result == expected
        ), f"Case {idx} failed: expected {expected}, got {result}"
    print("All tests passed!")
