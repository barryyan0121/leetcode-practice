"""2180. 统计各位数字之和为偶数的整数个数"""


class Solution:
    def countEven(self, num: int) -> int:
        ans = 0
        for x in range(1, num + 1):
            s = 0
            while x:
                s += x % 10
                x //= 10
            if s % 2 == 0:
                ans += 1
        return ans


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        (4, 2),
        (30, 14),
    ]
    for i, (num, expected) in enumerate(test_cases):
        result = sol.countEven(num)
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
