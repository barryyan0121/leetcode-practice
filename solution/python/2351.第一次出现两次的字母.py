"""2351. 第一次出现两次的字母"""


class Solution:
    def repeatedCharacter(self, s: str) -> str:
        seen: set[str] = set()
        for ch in s:
            if ch in seen:
                return ch
            seen.add(ch)
        return ""


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ("abccbaacz", "c"),
        ("abcdd", "d"),
    ]
    for i, (s, expected) in enumerate(test_cases):
        result = sol.repeatedCharacter(s)
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
