"""2834. 找出美丽数组的最小和"""


class Solution:
    def minimumPossibleSum(self, n: int, target: int) -> int:
        mod = 10**9 + 7
        m = min(n, target // 2)
        first = m * (m + 1) // 2
        rem = n - m
        second = rem * (2 * target + rem - 1) // 2
        return (first + second) % mod


if __name__ == "__main__":
    solution = Solution()
    test_cases = [
        (2, 3, 4),
        (3, 3, 8),
        (1, 1, 1),
    ]
    for idx, (n, target, expected) in enumerate(test_cases):
        result = solution.minimumPossibleSum(n, target)
        assert (
            result == expected
        ), f"Case {idx} failed: expected {expected}, got {result}"
    print("All tests passed!")
