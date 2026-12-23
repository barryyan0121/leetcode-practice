"""3660. 跳跃游戏 IX"""


class Solution:
    def maxValue(self, nums: list[int]) -> list[int]:
        n = len(nums)
        pref_max = [0] * n
        pref_max[0] = nums[0]
        for i in range(1, n):
            pref_max[i] = max(pref_max[i - 1], nums[i])

        suf_min = [0] * n
        suf_min[-1] = nums[-1]
        for i in range(n - 2, -1, -1):
            suf_min[i] = min(suf_min[i + 1], nums[i])

        ans = [0] * n
        ans[-1] = pref_max[-1]
        for i in range(n - 2, -1, -1):
            if pref_max[i] > suf_min[i + 1]:
                ans[i] = ans[i + 1]
            else:
                ans[i] = pref_max[i]
        return ans


if __name__ == "__main__":
    solution = Solution()
    test_cases = [
        ([2, 1, 3], [2, 2, 3]),
        ([2, 3, 1], [3, 3, 3]),
    ]
    for idx, (nums, expected) in enumerate(test_cases):
        result = solution.maxValue(nums)
        assert (
            result == expected
        ), f"Case {idx} failed: expected {expected}, got {result}"
    print("All tests passed!")
