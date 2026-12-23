"""1759. 统计同质子字符串的数目"""


class Solution:
    def countHomogenous(self, s: str) -> int:
        mod = 10**9 + 7
        ans = 0
        run = 0
        prev = ""
        for ch in s:
            if ch == prev:
                run += 1
            else:
                prev = ch
                run = 1
            ans = (ans + run) % mod
        return ans


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ("abbcccaa", 13),
        ("xy", 2),
        ("zzzzz", 15),
    ]
    for i, (s, expected) in enumerate(test_cases):
        result = sol.countHomogenous(s)
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
