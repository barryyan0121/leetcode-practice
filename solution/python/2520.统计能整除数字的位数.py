"""2520. 统计能整除数字的位数"""


class Solution:
    def countDigits(self, num: int) -> int:
        ans = 0
        x = num
        while x:
            d = x % 10
            if num % d == 0:
                ans += 1
            x //= 10
        return ans


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        (7, 1),
        (121, 2),
        (1248, 4),
    ]
    for i, (num, expected) in enumerate(test_cases):
        result = sol.countDigits(num)
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
