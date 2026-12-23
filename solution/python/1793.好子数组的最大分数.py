"""1793. 好子数组的最大分数"""


class Solution:
    def maximumScore(self, nums: list[int], k: int) -> int:
        n = len(nums)
        left = right = k
        min_val = nums[k]
        ans = min_val
        while left > 0 or right < n - 1:
            if left == 0:
                right += 1
                min_val = min(min_val, nums[right])
            elif right == n - 1:
                left -= 1
                min_val = min(min_val, nums[left])
            elif nums[left - 1] >= nums[right + 1]:
                left -= 1
                min_val = min(min_val, nums[left])
            else:
                right += 1
                min_val = min(min_val, nums[right])
            score = min_val * (right - left + 1)
            if score > ans:
                ans = score
        return ans


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([1, 4, 3, 7, 4, 5], 3, 15),
        ([5, 5, 4, 5, 4, 1, 1, 1], 0, 20),
    ]
    for i, (nums, k, expected) in enumerate(test_cases):
        result = sol.maximumScore(nums, k)
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
