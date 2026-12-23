"""2582. 递枕头"""


class Solution:
    def passThePillow(self, n: int, time: int) -> int:
        cycle = 2 * (n - 1)
        rem = time % cycle
        if rem < n:
            return 1 + rem
        return n - (rem - (n - 1))


if __name__ == "__main__":
    solution = Solution()
    test_cases = [
        (4, 5, 2),
        (3, 2, 3),
    ]
    for idx, (n, time, expected) in enumerate(test_cases):
        result = solution.passThePillow(n, time)
        assert (
            result == expected
        ), f"Case {idx} failed: expected {expected}, got {result}"
    print("All tests passed!")
