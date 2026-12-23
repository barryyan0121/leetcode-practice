"""3897. 连接二进制片段得到的最大值"""


class Solution:
    def maxValue(self, nums1: list[int], nums0: list[int]) -> int:
        mod = 10**9 + 7
        segs = sorted(
            zip(nums1, nums0),
            key=lambda x: (0 if x[1] == 0 else 1, -x[0], x[1]),
        )
        ans = 0
        for a, b in segs:
            if a:
                p = pow(2, a, mod)
                ans = (ans * p + p - 1) % mod
            if b:
                ans = (ans * pow(2, b, mod)) % mod
        return ans


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([1, 2], [1, 0], 14),
        ([3, 1], [0, 3], 120),
        ([0, 1], [2, 1], 8),
    ]
    for idx, (nums1, nums0, expected) in enumerate(test_cases):
        result = sol.maxValue(nums1, nums0)
        assert (
            result == expected
        ), f"Case {idx} failed: got {result}, expected {expected}"
    print("All test cases passed!")
