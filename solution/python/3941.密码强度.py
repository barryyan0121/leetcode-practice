"""3941. 密码强度"""


class Solution:
    def passwordStrength(self, password: str) -> int:
        score = 0
        for ch in set(password):
            if "a" <= ch <= "z":
                score += 1
            elif "A" <= ch <= "Z":
                score += 2
            elif "0" <= ch <= "9":
                score += 3
            elif ch in "!@#$":
                score += 5
        return score


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ("aA1!", 11),
        ("bbB11#", 11),
        ("!!!!", 5),
    ]
    for idx, (password, expected) in enumerate(test_cases):
        result = sol.passwordStrength(password)
        assert (
            result == expected
        ), f"Case {idx} failed: got {result}, expected {expected}"
    print("All test cases passed!")
