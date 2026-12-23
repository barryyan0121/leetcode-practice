"""2309. 兼具大小写的最好英文字母"""


class Solution:
    def greatestLetter(self, s: str) -> str:
        chars = set(s)
        for code in range(ord("Z"), ord("A") - 1, -1):
            up = chr(code)
            if up in chars and up.lower() in chars:
                return up
        return ""


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ("lEeTcOdE", "E"),
        ("arRAzFif", "R"),
        ("AbCdEfGhIjK", ""),
    ]
    for i, (s, expected) in enumerate(test_cases):
        result = sol.greatestLetter(s)
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
