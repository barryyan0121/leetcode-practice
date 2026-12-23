"""1753. 移除石子的最大得分"""


class Solution:
    def maximumScore(self, a: int, b: int, c: int) -> int:
        x, y, z = sorted((a, b, c))
        if x + y <= z:
            return x + y
        return (x + y + z) // 2


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        (2, 4, 6, 6),
        (4, 4, 6, 7),
        (1, 8, 8, 8),
    ]
    for i, (a, b, c, expected) in enumerate(test_cases):
        result = sol.maximumScore(a, b, c)
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
