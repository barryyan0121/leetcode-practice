"""2679. 矩阵中的和"""


class Solution:
    def matrixSum(self, nums: list[list[int]]) -> int:
        for row in nums:
            row.sort()
        return sum(max(col) for col in zip(*nums))


if __name__ == "__main__":
    solution = Solution()
    test_cases = [
        ([[7, 2, 1], [6, 4, 2], [6, 5, 3], [3, 2, 1]], 15),
        ([[1]], 1),
    ]
    for idx, (nums, expected) in enumerate(test_cases):
        result = solution.matrixSum([r[:] for r in nums])
        assert (
            result == expected
        ), f"Case {idx} failed: expected {expected}, got {result}"
    print("All tests passed!")
