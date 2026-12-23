"""2809. 使数组和小于等于 x 的最少时间"""


class Solution:
    def minimumTime(self, nums1: list[int], nums2: list[int], x: int) -> int:
        n = len(nums1)
        pairs = sorted(zip(nums2, nums1))
        dp = [0] * (n + 1)
        for b, a in pairs:
            for j in range(n, 0, -1):
                dp[j] = max(dp[j], dp[j - 1] + a + b * j)
        s1, s2 = sum(nums1), sum(nums2)
        for t in range(n + 1):
            if s1 + s2 * t - dp[t] <= x:
                return t
        return -1


if __name__ == "__main__":
    solution = Solution()
    test_cases = [
        ([1, 2, 3], [1, 2, 3], 4, 3),
        ([1, 2, 3], [3, 3, 3], 4, -1),
    ]
    for idx, (nums1, nums2, x, expected) in enumerate(test_cases):
        result = solution.minimumTime(nums1, nums2, x)
        assert (
            result == expected
        ), f"Case {idx} failed: expected {expected}, got {result}"
    print("All tests passed!")
