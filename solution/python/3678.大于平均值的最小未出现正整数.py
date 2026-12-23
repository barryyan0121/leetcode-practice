"""3678. 大于平均值的最小未出现正整数"""


class Solution:
    def smallestAbsent(self, nums: list[int]) -> int:
        s = set(nums)
        ans = max(1, sum(nums) // len(nums) + 1)
        while ans in s:
            ans += 1
        return ans


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([3, 5], 6),
        ([-1, 1, 2], 3),
        ([4, -1], 2),
    ]
    for i, (nums, expected) in enumerate(test_cases):
        result = sol.smallestAbsent(nums)
        assert result == expected, f"Case {i} failed: expected {expected}, got {result}"
    print(f"All {len(test_cases)} test cases passed!")
