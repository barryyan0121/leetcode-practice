"""3729. 统计有序数组中可被K整除的子数组数量"""

from collections import Counter


class Solution:
    def numGoodSubarrays(self, nums: list[int], k: int) -> int:
        cnt = Counter({0: 1})
        ans = 0
        s = 0
        for x in nums:
            s = (s + x) % k
            ans += cnt[s]
            cnt[s] += 1

        n = len(nums)
        i = 0
        while i < n:
            j = i + 1
            while j < n and nums[j] == nums[i]:
                j += 1
            m = j - i
            for h in range(1, m + 1):
                if (h * nums[i]) % k == 0:
                    ans -= m - h
            i = j

        return ans


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([1, 2, 3], 3, 3),
        ([2, 2, 2, 2, 2, 2], 6, 2),
    ]
    for i, (nums, k, expected) in enumerate(test_cases):
        result = sol.numGoodSubarrays(nums, k)
        assert result == expected, f"Case {i} failed: expected {expected}, got {result}"
    print(f"All {len(test_cases)} test cases passed!")
