"""2390. 从字符串中移除星号"""


class Solution:
    def removeStars(self, s: str) -> str:
        stack: list[str] = []
        for ch in s:
            if ch == "*":
                stack.pop()
            else:
                stack.append(ch)
        return "".join(stack)


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ("leet**cod*e", "lecoe"),
        ("erase*****", ""),
    ]
    for i, (s, expected) in enumerate(test_cases):
        result = sol.removeStars(s)
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
