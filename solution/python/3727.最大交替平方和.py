"""3727. 最大交替平方和"""


class Solution:
    def maxAlternatingSum(self, nums: list[int]) -> int:
        squares = sorted((x * x for x in nums), reverse=True)
        pos_count = (len(squares) + 1) // 2
        return sum(squares[:pos_count]) - sum(squares[pos_count:])


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([1, 2, 3], 12),
        ([1, -1, 2, -2, 3, -3], 16),
    ]
    for i, (nums, expected) in enumerate(test_cases):
        result = sol.maxAlternatingSum(nums)
        assert result == expected, f"Case {i} failed: expected {expected}, got {result}"
    print(f"All {len(test_cases)} test cases passed!")
