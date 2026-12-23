"""3648. 覆盖网格的最少传感器数目"""


class Solution:
    def minSensors(self, n: int, m: int, k: int) -> int:
        side = 2 * k + 1
        rows = (n + side - 1) // side
        cols = (m + side - 1) // side
        return rows * cols


if __name__ == "__main__":
    solution = Solution()
    test_cases = [
        (5, 5, 1, 4),
        (2, 2, 2, 1),
    ]
    for idx, (n, m, k, expected) in enumerate(test_cases):
        result = solution.minSensors(n, m, k)
        assert (
            result == expected
        ), f"Case {idx} failed: expected {expected}, got {result}"
    print("All tests passed!")
