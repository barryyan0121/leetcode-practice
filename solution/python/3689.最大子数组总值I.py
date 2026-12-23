"""3689. 最大子数组总值I"""


class Solution:
    def maxTotalValue(self, nums: list[int], k: int) -> int:
        return (max(nums) - min(nums)) * k


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([1, 3, 2], 2, 4),
        ([4, 2, 5, 1], 3, 12),
    ]
    for i, (nums, k, expected) in enumerate(test_cases):
        result = sol.maxTotalValue(nums, k)
        assert result == expected, f"Case {i} failed: expected {expected}, got {result}"
    print(f"All {len(test_cases)} test cases passed!")
