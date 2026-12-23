"""2652. 倍数求和"""


class Solution:
    def sumOfMultiples(self, n: int) -> int:
        def s(k: int) -> int:
            m = n // k
            return k * m * (m + 1) // 2

        return s(3) + s(5) + s(7) - s(15) - s(21) - s(35) + s(105)


if __name__ == "__main__":
    solution = Solution()
    test_cases = [
        (7, 21),
        (10, 40),
        (9, 30),
    ]
    for idx, (n, expected) in enumerate(test_cases):
        result = solution.sumOfMultiples(n)
        assert (
            result == expected
        ), f"Case {idx} failed: expected {expected}, got {result}"
    print("All tests passed!")
