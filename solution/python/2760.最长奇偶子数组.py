"""2760. 最长奇偶子数组"""


class Solution:
    def longestAlternatingSubarray(self, nums: list[int], threshold: int) -> int:
        n = len(nums)
        ans = 0
        i = 0
        while i < n:
            if nums[i] > threshold or nums[i] % 2 != 0:
                i += 1
                continue
            start = i
            i += 1
            while i < n and nums[i] <= threshold and nums[i] % 2 != nums[i - 1] % 2:
                i += 1
            ans = max(ans, i - start)
        return ans


if __name__ == "__main__":
    solution = Solution()
    test_cases = [
        ([3, 2, 5, 4], 5, 3),
        ([1, 2], 2, 1),
        ([2, 3, 4, 5], 4, 3),
    ]
    for idx, (nums, threshold, expected) in enumerate(test_cases):
        result = solution.longestAlternatingSubarray(nums, threshold)
        assert (
            result == expected
        ), f"Case {idx} failed: expected {expected}, got {result}"
    print("All tests passed!")
