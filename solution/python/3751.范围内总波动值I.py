"""3751. 范围内总波动值I"""


class Solution:
    def totalWaviness(self, num1: int, num2: int) -> int:
        ans = 0
        for x in range(num1, num2 + 1):
            s = str(x)
            for i in range(1, len(s) - 1):
                if (s[i] > s[i - 1] and s[i] > s[i + 1]) or (
                    s[i] < s[i - 1] and s[i] < s[i + 1]
                ):
                    ans += 1
        return ans


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        (120, 130, 3),
        (198, 202, 3),
        (4848, 4848, 2),
    ]
    for i, (num1, num2, expected) in enumerate(test_cases):
        result = sol.totalWaviness(num1, num2)
        assert result == expected, f"Case {i} failed: expected {expected}, got {result}"
    print(f"All {len(test_cases)} test cases passed!")
