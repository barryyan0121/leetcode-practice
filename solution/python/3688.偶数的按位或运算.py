"""3688. 偶数的按位或运算"""


class Solution:
    def evenNumberBitwiseORs(self, nums: list[int]) -> int:
        ans = 0
        for x in nums:
            if x % 2 == 0:
                ans |= x
        return ans


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([1, 2, 3, 4, 5, 6], 6),
        ([7, 9, 11], 0),
        ([1, 8, 16], 24),
    ]
    for i, (nums, expected) in enumerate(test_cases):
        result = sol.evenNumberBitwiseORs(nums)
        assert result == expected, f"Case {i} failed: expected {expected}, got {result}"
    print(f"All {len(test_cases)} test cases passed!")
