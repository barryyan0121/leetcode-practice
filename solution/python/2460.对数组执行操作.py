"""2460. 对数组执行操作"""


class Solution:
    def applyOperations(self, nums: list[int]) -> list[int]:
        n = len(nums)
        for i in range(n - 1):
            if nums[i] == nums[i + 1]:
                nums[i] *= 2
                nums[i + 1] = 0
        res = [x for x in nums if x != 0]
        res.extend([0] * (n - len(res)))
        return res


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([1, 2, 2, 1, 1, 0], [1, 4, 2, 0, 0, 0]),
        ([0, 1], [1, 0]),
    ]
    for i, (nums, expected) in enumerate(test_cases):
        result = sol.applyOperations(nums[:])
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
