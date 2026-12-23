"""3922. 使二进制字符串连贯的最少翻转次数"""


class Solution:
    def minFlips(self, s: str) -> int:
        n = len(s)
        ones = s.count("1")
        # 0 ones or 1 one
        ans = max(0, ones - 1)
        # all ones
        ans = min(ans, n - ones)
        # 10...01 (two ones at both ends)
        if n >= 2:
            flips_two = (
                (1 if s[0] == "0" else 0)
                + (1 if s[-1] == "0" else 0)
                + (ones - (1 if s[0] == "1" else 0) - (1 if s[-1] == "1" else 0))
            )
            ans = min(ans, flips_two)
        return ans


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ("1010", 1),
        ("0110", 1),
        ("1000", 0),
        ("10001", 0),
        ("11111", 0),
    ]
    for idx, (s, expected) in enumerate(test_cases):
        result = sol.minFlips(s)
        assert (
            result == expected
        ), f"Case {idx} failed: got {result}, expected {expected}"
    print("All test cases passed!")
