"""3950. 恰好一对连续置位"""


class Solution:
    def consecutiveSetBits(self, n: int) -> bool:
        return (n & (n >> 1)).bit_count() == 1


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        (6, True),
        (5, False),
        (7, False),
        (0, False),
        (12, True),
    ]
    for idx, (n, expected) in enumerate(test_cases):
        result = sol.consecutiveSetBits(n)
        assert (
            result == expected
        ), f"Case {idx} failed: got {result}, expected {expected}"
    print("All test cases passed!")
