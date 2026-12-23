"""1806. 还原排列的最少操作步数"""


class Solution:
    def reinitializePermutation(self, n: int) -> int:
        if n == 2:
            return 1
        pos = 1
        steps = 0
        while True:
            if pos % 2 == 0:
                pos //= 2
            else:
                pos = n // 2 + (pos - 1) // 2
            steps += 1
            if pos == 1:
                return steps


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        (2, 1),
        (4, 2),
        (6, 4),
    ]
    for i, (n, expected) in enumerate(test_cases):
        result = sol.reinitializePermutation(n)
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
