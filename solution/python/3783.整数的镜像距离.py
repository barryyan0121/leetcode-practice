"""3783. 整数的镜像距离"""


class Solution:
    def mirrorDistance(self, n: int) -> int:
        return abs(n - int(str(n)[::-1]))


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        (25, 27),
        (10, 9),
        (7, 0),
    ]
    for idx, (n, expected) in enumerate(test_cases):
        result = sol.mirrorDistance(n)
        assert (
            result == expected
        ), f"Case {idx} failed: got {result}, expected {expected}"
    print("All test cases passed!")
