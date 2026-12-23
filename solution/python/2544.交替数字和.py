"""2544. 交替数字和"""


class Solution:
    def alternateDigitSum(self, n: int) -> int:
        ans = 0
        sign = 1
        for ch in str(n):
            ans += sign * int(ch)
            sign = -sign
        return ans


if __name__ == "__main__":
    solution = Solution()
    test_cases = [
        (521, 4),
        (111, 1),
        (886996, 0),
    ]
    for idx, (n, expected) in enumerate(test_cases):
        result = solution.alternateDigitSum(n)
        assert (
            result == expected
        ), f"Case {idx} failed: expected {expected}, got {result}"
    print("All tests passed!")
