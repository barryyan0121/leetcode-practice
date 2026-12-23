"""3674. 数组元素相等的最小操作次数"""


class Solution:
    def minOperations(self, nums: list[int]) -> int:
        return 0 if len(set(nums)) == 1 else 1


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([1, 2], 1),
        ([5, 5, 5], 0),
        ([7], 0),
    ]
    for i, (nums, expected) in enumerate(test_cases):
        result = sol.minOperations(nums)
        assert result == expected, f"Case {i} failed: expected {expected}, got {result}"
    print(f"All {len(test_cases)} test cases passed!")
