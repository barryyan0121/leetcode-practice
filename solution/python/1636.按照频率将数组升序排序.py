"""1636. 按照频率将数组升序排序"""

from collections import Counter


class Solution:
    def frequencySort(self, nums: list[int]) -> list[int]:
        freq = Counter(nums)
        return sorted(nums, key=lambda x: (freq[x], -x))


if __name__ == "__main__":
    test_cases = [
        ([1, 1, 2, 2, 2, 3], [3, 1, 1, 2, 2, 2]),
        ([2, 3, 1, 3, 2], [1, 3, 3, 2, 2]),
        ([-1, 1, -6, 4, 5, -6, 1, 4, 1], [5, -1, 4, 4, -6, -6, 1, 1, 1]),
    ]
    for _, (nums, expected) in enumerate(test_cases):
        assert Solution().frequencySort(nums) == expected
