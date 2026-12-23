"""1726. 同积元组"""

from collections import Counter


class Solution:
    def tupleSameProduct(self, nums: list[int]) -> int:
        cnt: Counter[int] = Counter()
        n = len(nums)
        for i in range(n):
            for j in range(i + 1, n):
                cnt[nums[i] * nums[j]] += 1
        return sum(v * (v - 1) * 4 for v in cnt.values())


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([2, 3, 4, 6], 8),
        ([1, 2, 4, 5, 10], 16),
    ]
    for i, (nums, expected) in enumerate(test_cases):
        result = sol.tupleSameProduct(nums)
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
