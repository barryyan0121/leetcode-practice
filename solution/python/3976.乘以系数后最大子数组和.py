"""3976. 乘以系数后最大子数组和"""

from typing import List


class Solution:
    def maxSubarraySum(self, nums: List[int], k: int) -> int:
        neg_inf = -(10**30)

        def best_for(fn) -> int:
            dp0 = neg_inf
            dp1 = neg_inf
            dp2 = neg_inf
            best = neg_inf
            for x in nums:
                fx = fn(x)
                ndp2 = max(dp1, dp2) + x
                ndp1 = max(dp0, dp1, 0) + fx
                ndp0 = max(dp0, 0) + x
                dp0, dp1, dp2 = ndp0, ndp1, ndp2
                if dp0 > best:
                    best = dp0
                if dp1 > best:
                    best = dp1
                if dp2 > best:
                    best = dp2
            return best

        return max(best_for(lambda x: x * k), best_for(lambda x: int(x / k)))


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([1, -2, 3, 4, -5], 2, 14),
        ([-5, -4, -3], 2, -1),
        ([-7], 3, -2),
    ]
    for idx, (nums, k, expected) in enumerate(test_cases):
        result = sol.maxSubarraySum(nums, k)
        assert (
            result == expected
        ), f"Case {idx} failed: got {result}, expected {expected}"
    print("All test cases passed!")
