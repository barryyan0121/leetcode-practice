"""3719. 最长平衡子数组I"""


class Solution:
    def longestBalanced(self, nums: list[int]) -> int:
        n = len(nums)
        ans = 0
        for i in range(n):
            cnt = [0, 0]
            seen = set()
            for j in range(i, n):
                x = nums[j]
                if x not in seen:
                    seen.add(x)
                    cnt[x & 1] += 1
                if cnt[0] == cnt[1] and j - i + 1 > ans:
                    ans = j - i + 1
        return ans


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([2, 5, 4, 3], 4),
        ([3, 2, 2, 5, 4], 5),
        ([1, 2, 3, 2], 3),
    ]
    for i, (nums, expected) in enumerate(test_cases):
        result = sol.longestBalanced(nums)
        assert result == expected, f"Case {i} failed: expected {expected}, got {result}"
    print(f"All {len(test_cases)} test cases passed!")
