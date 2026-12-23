"""3755. 最大平衡异或子数组的长度"""


class Solution:
    def maxBalancedSubarray(self, nums: list[int]) -> int:
        first: dict[tuple[int, int], int] = {(0, 0): -1}
        xor_val = 0
        diff = 0
        ans = 0
        for i, x in enumerate(nums):
            xor_val ^= x
            diff += 1 if x % 2 == 0 else -1
            key = (xor_val, diff)
            if key in first:
                length = i - first[key]
                if length > ans:
                    ans = length
            else:
                first[key] = i
        return ans


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([3, 1, 3, 2, 0], 4),
        ([3, 2, 8, 5, 4, 14, 9, 15], 8),
        ([0], 0),
    ]
    for i, (nums, expected) in enumerate(test_cases):
        result = sol.maxBalancedSubarray(nums)
        assert result == expected, f"Case {i} failed: expected {expected}, got {result}"
    print(f"All {len(test_cases)} test cases passed!")
