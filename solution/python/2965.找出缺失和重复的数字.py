"""2965. 找出缺失和重复的数字"""


class Solution:
    def findMissingAndRepeatedValues(self, grid: list[list[int]]) -> list[int]:
        n = len(grid)
        cnt = [0] * (n * n + 1)
        for row in grid:
            for x in row:
                cnt[x] += 1
        dup = missing = 0
        for v in range(1, n * n + 1):
            if cnt[v] == 2:
                dup = v
            elif cnt[v] == 0:
                missing = v
        return [dup, missing]


if __name__ == "__main__":
    solution = Solution()
    test_cases = [
        ([[1, 3], [2, 2]], [2, 4]),
        ([[9, 1, 7], [8, 9, 2], [3, 4, 6]], [9, 5]),
    ]
    for idx, (grid, expected) in enumerate(test_cases):
        result = solution.findMissingAndRepeatedValues(grid)
        assert (
            result == expected
        ), f"Case {idx} failed: expected {expected}, got {result}"
    print("All tests passed!")
