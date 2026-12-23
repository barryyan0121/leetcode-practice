"""2578. 最小和分割"""


class Solution:
    def splitNum(self, num: int) -> int:
        digits = sorted(str(num))
        a = int("".join(digits[0::2]))
        b = int("".join(digits[1::2]))
        return a + b


if __name__ == "__main__":
    solution = Solution()
    test_cases = [
        (4325, 59),
        (687, 75),
    ]
    for idx, (num, expected) in enumerate(test_cases):
        result = solution.splitNum(num)
        assert (
            result == expected
        ), f"Case {idx} failed: expected {expected}, got {result}"
    print("All tests passed!")
