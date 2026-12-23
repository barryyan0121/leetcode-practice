"""1784. 检查二进制字符串字段"""


class Solution:
    def checkOnesSegment(self, s: str) -> bool:
        return "01" not in s


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ("1001", False),
        ("110", True),
        ("1", True),
    ]
    for i, (s, expected) in enumerate(test_cases):
        result = sol.checkOnesSegment(s)
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
