"""2357. 使数组中所有元素都等于零"""


class Solution:
    def minimumOperations(self, nums: list[int]) -> int:
        return len({x for x in nums if x > 0})


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([1, 5, 0, 3, 5], 3),
        ([0], 0),
    ]
    for i, (nums, expected) in enumerate(test_cases):
        result = sol.minimumOperations(nums)
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
