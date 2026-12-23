"""1814. 统计一个数组中好对子的数目"""

from collections import Counter


class Solution:
    def countNicePairs(self, nums: list[int]) -> int:
        mod = 10**9 + 7
        cnt: Counter[int] = Counter()
        ans = 0
        for x in nums:
            rev = int(str(x)[::-1])
            key = x - rev
            ans = (ans + cnt[key]) % mod
            cnt[key] += 1
        return ans


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([42, 11, 1, 97], 2),
        ([13, 10, 35, 24, 76], 4),
    ]
    for i, (nums, expected) in enumerate(test_cases):
        result = sol.countNicePairs(nums)
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
