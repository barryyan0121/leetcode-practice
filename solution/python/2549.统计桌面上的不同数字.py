"""2549. 统计桌面上的不同数字"""


class Solution:
    def distinctIntegers(self, n: int) -> int:
        return 1 if n == 1 else n - 1


if __name__ == "__main__":
    solution = Solution()
    test_cases = [
        (5, 4),
        (3, 2),
        (1, 1),
    ]
    for idx, (n, expected) in enumerate(test_cases):
        result = solution.distinctIntegers(n)
        assert (
            result == expected
        ), f"Case {idx} failed: expected {expected}, got {result}"
    print("All tests passed!")
