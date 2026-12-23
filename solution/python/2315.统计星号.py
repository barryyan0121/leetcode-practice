"""2315. 统计星号"""


class Solution:
    def countAsterisks(self, s: str) -> int:
        inside = False
        ans = 0
        for ch in s:
            if ch == "|":
                inside = not inside
            elif ch == "*" and not inside:
                ans += 1
        return ans


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ("l|*e*et|c**o|*de|", 2),
        ("iamprogrammer", 0),
        ("yo|uar|e**|b|e***au|tifu|l", 5),
    ]
    for i, (s, expected) in enumerate(test_cases):
        result = sol.countAsterisks(s)
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
