"""2903. 找出满足差值条件的下标 I"""


class Solution:
    def findIndices(
        self, nums: list[int], indexDifference: int, valueDifference: int
    ) -> list[int]:
        min_idx = max_idx = 0
        for j in range(indexDifference, len(nums)):
            i = j - indexDifference
            if nums[i] < nums[min_idx]:
                min_idx = i
            if nums[i] > nums[max_idx]:
                max_idx = i
            if nums[j] - nums[min_idx] >= valueDifference:
                return [min_idx, j]
            if nums[max_idx] - nums[j] >= valueDifference:
                return [max_idx, j]
        return [-1, -1]


if __name__ == "__main__":
    solution = Solution()
    test_cases = [
        ([5, 1, 4, 1], 2, 4, True),
        ([2, 1], 0, 0, True),
        ([1, 2, 3], 2, 4, False),
    ]
    for idx, (nums, idiff, vdiff, possible) in enumerate(test_cases):
        res = solution.findIndices(nums, idiff, vdiff)
        if not possible:
            assert res == [-1, -1], f"Case {idx} failed: expected [-1, -1], got {res}"
        else:
            i, j = res
            assert (
                abs(i - j) >= idiff and abs(nums[i] - nums[j]) >= vdiff
            ), f"Case {idx} invalid: {res}"
    print("All tests passed!")
