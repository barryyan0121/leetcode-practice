"""3654. 删除可整除和后的最小数组和"""


class Solution:
    def minArraySum(self, nums: list[int], k: int) -> int:
        inf = 10**18
        min_dp = [inf] * k
        min_dp[0] = 0
        prefix = 0
        dp = 0
        for x in nums:
            prefix += x
            r = prefix % k
            # Either keep x (dp + x) or delete a suffix ending here matching residue r
            dp = min(dp + x, min_dp[r])
            if dp < min_dp[r]:
                min_dp[r] = dp
        return dp


if __name__ == "__main__":
    solution = Solution()
    test_cases = [
        ([1, 1, 1], 2, 1),
        ([3, 1, 4, 1, 5], 3, 5),
    ]
    for idx, (nums, k, expected) in enumerate(test_cases):
        result = solution.minArraySum(nums, k)
        assert (
            result == expected
        ), f"Case {idx} failed: expected {expected}, got {result}"
    print("All tests passed!")
