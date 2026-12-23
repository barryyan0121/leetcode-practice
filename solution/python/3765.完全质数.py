"""3765. 完全质数"""

from math import isqrt


class Solution:
    def completePrime(self, num: int) -> bool:
        def is_prime(x: int) -> bool:
            if x < 2:
                return False
            if x < 4:
                return True
            if x % 2 == 0 or x % 3 == 0:
                return False
            limit = isqrt(x)
            d = 5
            while d <= limit:
                if x % d == 0 or x % (d + 2) == 0:
                    return False
                d += 6
            return True

        s = str(num)
        for i in range(1, len(s) + 1):
            if not is_prime(int(s[:i])) or not is_prime(int(s[-i:])):
                return False
        return True


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        (23, True),
        (39, False),
        (7, True),
        (1, False),
        (373, True),
    ]
    for idx, (num, expected) in enumerate(test_cases):
        result = sol.completePrime(num)
        assert (
            result == expected
        ), f"Case {idx} failed: got {result}, expected {expected}"
    print("All test cases passed!")
