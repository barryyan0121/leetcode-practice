"""2696. 删除子串后的最小字符串长度"""


class Solution:
    def minLength(self, s: str) -> int:
        stack: list[str] = []
        for ch in s:
            if stack and (
                (stack[-1] == "A" and ch == "B") or (stack[-1] == "C" and ch == "D")
            ):
                stack.pop()
            else:
                stack.append(ch)
        return len(stack)


if __name__ == "__main__":
    solution = Solution()
    test_cases = [
        ("ABFCACDB", 2),
        ("ACBBD", 5),
    ]
    for idx, (s, expected) in enumerate(test_cases):
        result = solution.minLength(s)
        assert (
            result == expected
        ), f"Case {idx} failed: expected {expected}, got {result}"
    print("All tests passed!")
