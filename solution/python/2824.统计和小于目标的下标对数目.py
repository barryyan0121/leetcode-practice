"""2824. 统计和小于目标的下标对数目"""


class Solution:
    def countPairs(self, nums: list[int], target: int) -> int:
        nums.sort()
        ans = 0
        left, right = 0, len(nums) - 1
        while left < right:
            if nums[left] + nums[right] < target:
                ans += right - left
                left += 1
            else:
                right -= 1
        return ans


if __name__ == "__main__":
    solution = Solution()
    test_cases = [
        ([-1, 1, 2, 3, 1], 2, 3),
        ([-6, 2, 5, -2, -7, -1, 3], -2, 10),
    ]
    for idx, (nums, target, expected) in enumerate(test_cases):
        result = solution.countPairs(nums[:], target)
        assert (
            result == expected
        ), f"Case {idx} failed: expected {expected}, got {result}"
    print("All tests passed!")
