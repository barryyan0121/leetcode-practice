"""3736. 最小操作次数使数组元素相等III"""


class Solution:
    def minMoves(self, nums: list[int]) -> int:
        mx = max(nums)
        return sum(mx - x for x in nums)


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([2, 1, 3], 3),
        ([4, 4, 5], 2),
    ]
    for i, (nums, expected) in enumerate(test_cases):
        result = sol.minMoves(nums)
        assert result == expected, f"Case {i} failed: expected {expected}, got {result}"
    print(f"All {len(test_cases)} test cases passed!")
