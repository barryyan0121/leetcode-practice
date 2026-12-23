"""2917. 找出数组中的 K-or 值"""


class Solution:
    def findKOr(self, nums: list[int], k: int) -> int:
        ans = 0
        for bit in range(31):
            if sum((x >> bit) & 1 for x in nums) >= k:
                ans |= 1 << bit
        return ans


if __name__ == "__main__":
    solution = Solution()
    test_cases = [
        ([7, 12, 9, 8, 9, 15], 4, 9),
        ([2, 12, 1, 11, 4, 5], 6, 0),
        ([10, 8, 5, 9, 11, 6, 8], 1, 15),
    ]
    for idx, (nums, k, expected) in enumerate(test_cases):
        result = solution.findKOr(nums, k)
        assert (
            result == expected
        ), f"Case {idx} failed: expected {expected}, got {result}"
    print("All tests passed!")
