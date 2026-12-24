"""3959. 判定好整数"""


class Solution:
    def checkGoodInteger(self, n: int) -> bool:
        digit_sum = 0
        sq_sum = 0
        while n > 0:
            d = n % 10
            digit_sum += d
            sq_sum += d * d
            n //= 10
        return sq_sum - digit_sum >= 50


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        (1000, False),
        (19, True),
        (8, True),
    ]
    for idx, (n, expected) in enumerate(test_cases):
        result = sol.checkGoodInteger(n)
        assert (
            result == expected
        ), f"Case {idx} failed: got {result}, expected {expected}"
    print("All test cases passed!")
