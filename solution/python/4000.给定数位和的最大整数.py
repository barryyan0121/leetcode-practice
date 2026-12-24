"""4000. 给定数位和的最大整数"""


class Solution:
    def largestInteger(self, n: int, s: int) -> int:
        if s > 9 * n:
            return -1
        if s == 0:
            return 0
        res = 0
        rem = s
        for _ in range(n):
            d = min(9, rem)
            res = res * 10 + d
            rem -= d
        return res


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        (2, 9, 90),
        (2, 19, -1),
        (5, 0, 0),
        (3, 27, 999),
    ]
    for idx, (n, s, expected) in enumerate(test_cases):
        result = sol.largestInteger(n, s)
        assert (
            result == expected
        ), f"Case {idx} failed: got {result}, expected {expected}"
    print("All test cases passed!")
