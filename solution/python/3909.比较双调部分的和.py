"""3909. 比较双调部分的和"""


class Solution:
    def compareBitonicSums(self, nums: list[int]) -> int:
        n = len(nums)
        peak = 0
        for i in range(1, n):
            if nums[i] > nums[peak]:
                peak = i
            else:
                break
        asc_sum = sum(nums[: peak + 1])
        desc_sum = sum(nums[peak:])
        if asc_sum > desc_sum:
            return 0
        if desc_sum > asc_sum:
            return 1
        return -1


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([1, 3, 2, 1], 1),
        ([2, 4, 5, 2], 0),
        ([1, 2, 4, 3], -1),
    ]
    for idx, (nums, expected) in enumerate(test_cases):
        result = sol.compareBitonicSums(nums)
        assert (
            result == expected
        ), f"Case {idx} failed: got {result}, expected {expected}"
    print("All test cases passed!")
