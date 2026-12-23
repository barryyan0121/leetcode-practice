"""2938. 区分黑球与白球"""


class Solution:
    def minimumSteps(self, s: str) -> int:
        ones = 0
        ans = 0
        for ch in s:
            if ch == "1":
                ones += 1
            else:
                ans += ones
        return ans


if __name__ == "__main__":
    solution = Solution()
    test_cases = [
        ("101", 1),
        ("100", 2),
        ("0111", 0),
    ]
    for idx, (s, expected) in enumerate(test_cases):
        result = solution.minimumSteps(s)
        assert (
            result == expected
        ), f"Case {idx} failed: expected {expected}, got {result}"
    print("All tests passed!")
