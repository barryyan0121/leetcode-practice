"""3287. 求出数组中最大序列值"""


class Solution:
    def maxValue(self, nums: list[int], k: int) -> int:
        n = len(nums)
        pref: list[set[int]] = [set() for _ in range(n)]
        dp: list[set[int]] = [set() for _ in range(k + 1)]
        dp[0].add(0)
        for i, x in enumerate(nums):
            for j in range(min(k - 1, i), -1, -1):
                for val in dp[j]:
                    dp[j + 1].add(val | x)
            if i >= k - 1:
                pref[i] = set(dp[k])

        dp = [set() for _ in range(k + 1)]
        dp[0].add(0)
        ans = 0
        for i in range(n - 1, k - 1, -1):
            x = nums[i]
            for j in range(min(k - 1, n - 1 - i), -1, -1):
                for val in dp[j]:
                    dp[j + 1].add(val | x)
            if n - i >= k:
                for a in pref[i - 1]:
                    for b in dp[k]:
                        if (a ^ b) > ans:
                            ans = a ^ b
        return ans


if __name__ == "__main__":
    solution = Solution()
    test_cases = [
        ([2, 6, 7], 1, 5),
        ([4, 2, 5, 6, 7], 2, 2),
    ]
    for idx, (nums, k, expected) in enumerate(test_cases):
        result = solution.maxValue(nums, k)
        assert (
            result == expected
        ), f"Case {idx} failed: expected {expected}, got {result}"
    print("All tests passed!")
