"""3954. 区间内的兼容数字之和 I"""


class Solution:
    def sumOfGoodIntegers(self, n: int, k: int) -> int:
        return sum(x for x in range(max(1, n - k), n + k + 1) if (n & x) == 0)


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        (2, 3, 10),
        (5, 1, 0),
        (1, 2, 2),
    ]
    for idx, (n, k, expected) in enumerate(test_cases):
        result = sol.sumOfGoodIntegers(n, k)
        assert (
            result == expected
        ), f"Case {idx} failed: got {result}, expected {expected}"
    print("All test cases passed!")
