"""2042. 检查句子中的数字是否递增"""


class Solution:
    def areNumbersAscending(self, s: str) -> bool:
        prev = -1
        for tok in s.split():
            if tok.isdigit():
                val = int(tok)
                if val <= prev:
                    return False
                prev = val
        return True


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ("1 box has 3 blue 4 red 6 green and 12 yellow marbles", True),
        ("hello world 5 x 5", False),
        ("sunset is at 7 51 pm overnight lows will be in the low 50 and 60 s", False),
    ]
    for i, (s, expected) in enumerate(test_cases):
        result = sol.areNumbersAscending(s)
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
