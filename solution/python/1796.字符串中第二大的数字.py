"""1796. 字符串中第二大的数字"""


class Solution:
    def secondHighest(self, s: str) -> int:
        first = second = -1
        for ch in s:
            if ch.isdigit():
                d = int(ch)
                if d > first:
                    second = first
                    first = d
                elif first > d > second:
                    second = d
        return second


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ("dfa12321afd", 2),
        ("abc1111", -1),
        ("ck077", 0),
    ]
    for i, (s, expected) in enumerate(test_cases):
        result = sol.secondHighest(s)
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
