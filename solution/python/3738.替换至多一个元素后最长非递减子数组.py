"""3738. 替换至多一个元素后最长非递减子数组"""


class Solution:
    def longestSubarray(self, nums: list[int]) -> int:
        n = len(nums)
        left = [1] * n
        right = [1] * n
        for i in range(1, n):
            if nums[i] >= nums[i - 1]:
                left[i] = left[i - 1] + 1
        for i in range(n - 2, -1, -1):
            if nums[i] <= nums[i + 1]:
                right[i] = right[i + 1] + 1

        ans = max(left)
        for i in range(n):
            a = left[i - 1] if i > 0 else 0
            b = right[i + 1] if i + 1 < n else 0
            if i > 0 and i + 1 < n and nums[i - 1] > nums[i + 1]:
                cand = max(a, b) + 1
            else:
                cand = a + b + 1
            if cand > ans:
                ans = cand
        return ans


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([1, 2, 3, 1, 2], 4),
        ([2, 2, 2, 2, 2], 5),
        ([5], 1),
    ]
    for i, (nums, expected) in enumerate(test_cases):
        result = sol.longestSubarray(nums)
        assert result == expected, f"Case {i} failed: expected {expected}, got {result}"
    print(f"All {len(test_cases)} test cases passed!")
