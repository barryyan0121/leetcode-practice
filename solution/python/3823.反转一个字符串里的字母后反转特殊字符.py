"""3823. 反转一个字符串里的字母后反转特殊字符"""


class Solution:
    def reverseByType(self, s: str) -> str:
        letters = [ch for ch in s if ch.isalpha()]
        specials = [ch for ch in s if not ch.isalpha()]
        return "".join(letters.pop() if ch.isalpha() else specials.pop() for ch in s)


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        (")ebc#da@f(", "(fad@cb#e)"),
        ("z", "z"),
        ("!@#$%^&*()", ")(*&^%$#@!"),
    ]
    for idx, (s, expected) in enumerate(test_cases):
        result = sol.reverseByType(s)
        assert (
            result == expected
        ), f"Case {idx} failed: got {result}, expected {expected}"
    print("All test cases passed!")
