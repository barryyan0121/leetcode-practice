"""3703. 移除K-平衡子字符串"""


class Solution:
    def removeSubstring(self, s: str, k: int) -> str:
        stack: list[list] = []
        for ch in s:
            if stack and stack[-1][0] == ch:
                stack[-1][1] += 1
            else:
                stack.append([ch, 1])

            if (
                len(stack) >= 2
                and stack[-2][0] == "("
                and stack[-2][1] >= k
                and stack[-1][0] == ")"
                and stack[-1][1] == k
            ):
                stack.pop()
                stack[-1][1] -= k
                if stack[-1][1] == 0:
                    stack.pop()

        return "".join(ch * cnt for ch, cnt in stack)


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ("(())", 1, ""),
        ("(()(", 1, "(("),
        ("((()))()()()", 3, "()()()"),
    ]
    for i, (s, k, expected) in enumerate(test_cases):
        result = sol.removeSubstring(s, k)
        assert result == expected, f"Case {i} failed: expected {expected}, got {result}"
    print(f"All {len(test_cases)} test cases passed!")
