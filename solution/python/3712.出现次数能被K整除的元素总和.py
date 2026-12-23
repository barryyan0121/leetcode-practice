"""3712. 出现次数能被K整除的元素总和"""

from collections import Counter


class Solution:
    def sumDivisibleByK(self, nums: list[int], k: int) -> int:
        cnt = Counter(nums)
        return sum(val * freq for val, freq in cnt.items() if freq % k == 0)


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([1, 2, 2, 3, 3, 3, 3, 4], 2, 16),
        ([1, 2, 3, 4, 5], 2, 0),
        ([4, 4, 4, 1, 2, 3], 3, 12),
    ]
    for i, (nums, k, expected) in enumerate(test_cases):
        result = sol.sumDivisibleByK(nums, k)
        assert result == expected, f"Case {i} failed: expected {expected}, got {result}"
    print(f"All {len(test_cases)} test cases passed!")
