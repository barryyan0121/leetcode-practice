"""1827. 最少操作使数组递增"""


class Solution:
    def minOperations(self, nums: list[int]) -> int:
        ans = 0
        prev = nums[0]
        for x in nums[1:]:
            if x <= prev:
                prev += 1
                ans += prev - x
            else:
                prev = x
        return ans


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([1, 1, 1], 3),
        ([1, 5, 2, 4, 1], 14),
        ([8], 0),
    ]
    for i, (nums, expected) in enumerate(test_cases):
        result = sol.minOperations(nums)
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
