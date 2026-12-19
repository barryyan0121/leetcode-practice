"""1616. 分割两个字符串得到回文串"""


class Solution:
    def checkPalindromeFormation(self, a: str, b: str) -> bool:
        def is_pal(s: str, l: int, r: int) -> bool:
            while l < r:
                if s[l] != s[r]:
                    return False
                l += 1
                r -= 1
            return True

        def check(x: str, y: str) -> bool:
            l, r = 0, len(x) - 1
            while l < r and x[l] == y[r]:
                l += 1
                r -= 1
            return is_pal(x, l, r) or is_pal(y, l, r)

        return check(a, b) or check(b, a)


if __name__ == "__main__":
    test_cases = [
        (("x", "y"), True),
        (("abdef", "fecab"), True),
        (("ulacfd", "jizalu"), True),
        (("xbdef", "xecab"), False),
    ]
    for _, (args, expected) in enumerate(test_cases):
        assert Solution().checkPalindromeFormation(*args) == expected
