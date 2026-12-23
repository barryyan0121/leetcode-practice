"""2395. 和相等的子数组"""


class Solution:
    def findSubarrays(self, nums: list[int]) -> bool:
        seen: set[int] = set()
        for i in range(len(nums) - 1):
            s = nums[i] + nums[i + 1]
            if s in seen:
                return True
            seen.add(s)
        return False


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([4, 2, 4], True),
        ([1, 2, 3, 4, 5], False),
        ([0, 0, 0], True),
    ]
    for i, (nums, expected) in enumerate(test_cases):
        result = sol.findSubarrays(nums)
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
