"""1954. 收集足够苹果的最小花园周长"""


class Solution:
    def minimumPerimeter(self, neededApples: int) -> int:
        lo, hi = 1, 100000
        while lo < hi:
            mid = (lo + hi) // 2
            if 2 * mid * (mid + 1) * (2 * mid + 1) >= neededApples:
                hi = mid
            else:
                lo = mid + 1
        return 8 * lo


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        (1, 8),
        (13, 16),
        (1000000000, 5040),
    ]
    for i, (needed, expected) in enumerate(test_cases):
        result = sol.minimumPerimeter(needed)
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
