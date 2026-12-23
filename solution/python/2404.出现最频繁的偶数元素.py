"""2404. 出现最频繁的偶数元素"""

from collections import Counter


class Solution:
    def mostFrequentEven(self, nums: list[int]) -> int:
        cnt = Counter(x for x in nums if x % 2 == 0)
        if not cnt:
            return -1
        return min(cnt, key=lambda x: (-cnt[x], x))


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([0, 1, 2, 2, 4, 4, 1], 2),
        ([4, 4, 4, 9, 2, 4], 4),
        ([29, 47, 21, 41, 13, 37, 25, 7], -1),
    ]
    for i, (nums, expected) in enumerate(test_cases):
        result = sol.mostFrequentEven(nums)
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
