"""2413. 最小偶倍数"""


class Solution:
    def smallestEvenMultiple(self, n: int) -> int:
        return n if n % 2 == 0 else n * 2


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        (5, 10),
        (6, 6),
    ]
    for i, (n, expected) in enumerate(test_cases):
        result = sol.smallestEvenMultiple(n)
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
