"""2235. 两整数相加"""


class Solution:
    def sum(self, num1: int, num2: int) -> int:
        return num1 + num2


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        (12, 5, 17),
        (-10, 4, -6),
    ]
    for i, (num1, num2, expected) in enumerate(test_cases):
        result = sol.sum(num1, num2)
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
