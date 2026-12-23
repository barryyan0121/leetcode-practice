"""1807. 替换字符串中的括号内容"""


class Solution:
    def evaluate(self, s: str, knowledge: list[list[str]]) -> str:
        mapping = dict(knowledge)
        res: list[str] = []
        i = 0
        n = len(s)
        while i < n:
            if s[i] == "(":
                j = s.find(")", i + 1)
                key = s[i + 1 : j]
                res.append(mapping.get(key, "?"))
                i = j + 1
            else:
                res.append(s[i])
                i += 1
        return "".join(res)


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        (
            "(name)is(age)yearsold",
            [["name", "bob"], ["age", "two"]],
            "bobistwoyearsold",
        ),
        ("hi(name)", [["a", "b"]], "hi?"),
        ("(a)(a)(a)aaa", [["a", "yes"]], "yesyesyesaaa"),
    ]
    for i, (s, knowledge, expected) in enumerate(test_cases):
        result = sol.evaluate(s, knowledge)
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
