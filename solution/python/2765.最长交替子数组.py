"""2765. 最长交替子数组"""


class Solution:
    def alternatingSubarray(self, nums: list[int]) -> int:
        n = len(nums)
        ans = -1
        for i in range(n - 1):
            if nums[i + 1] - nums[i] != 1:
                continue
            j = i + 2
            while j < n and nums[j] == nums[j - 2]:
                j += 1
            ans = max(ans, j - i)
        return ans


if __name__ == "__main__":
    solution = Solution()
    test_cases = [
        ([2, 3, 4, 3, 4], 4),
        ([4, 5, 6], 2),
    ]
    for idx, (nums, expected) in enumerate(test_cases):
        result = solution.alternatingSubarray(nums)
        assert (
            result == expected
        ), f"Case {idx} failed: expected {expected}, got {result}"
    print("All tests passed!")
