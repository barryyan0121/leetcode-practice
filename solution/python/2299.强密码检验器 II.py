"""2299. 强密码检验器 II"""


class Solution:
    def strongPasswordCheckerII(self, password: str) -> bool:
        if len(password) < 8:
            return False
        specials = set("!@#$%^&*()-+")
        has_lower = has_upper = has_digit = has_special = False
        for i, ch in enumerate(password):
            if i > 0 and ch == password[i - 1]:
                return False
            if ch.islower():
                has_lower = True
            elif ch.isupper():
                has_upper = True
            elif ch.isdigit():
                has_digit = True
            elif ch in specials:
                has_special = True
        return has_lower and has_upper and has_digit and has_special


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ("IloveLe3tcode!", True),
        ("Me+You--IsMyDream", False),
        ("1aB!", False),
    ]
    for i, (password, expected) in enumerate(test_cases):
        result = sol.strongPasswordCheckerII(password)
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
