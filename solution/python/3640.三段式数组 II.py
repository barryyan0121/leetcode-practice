"""3640. 三段式数组 II"""


class Solution:
    def maxSumTrionic(self, nums: list[int]) -> int:
        neg_inf = -(10**18)
        ans = neg_inf
        a = b = c = neg_inf
        prev = nums[0]
        for curr in nums[1:]:
            na = nb = nc = neg_inf
            if curr > prev:
                na = max(a, prev) + curr
                nc = max(b, c) + curr
            elif curr < prev:
                nb = max(a, b) + curr
            a, b, c = na, nb, nc
            if c > ans:
                ans = c
            prev = curr
        return ans


if __name__ == "__main__":
    solution = Solution()
    test_cases = [
        ([0, -2, -1, -3, 0, 2, -1], -4),
        ([1, 4, 2, 7], 14),
    ]
    for idx, (nums, expected) in enumerate(test_cases):
        result = solution.maxSumTrionic(nums)
        assert (
            result == expected
        ), f"Case {idx} failed: expected {expected}, got {result}"
    print("All tests passed!")
