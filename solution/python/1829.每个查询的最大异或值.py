"""1829. 每个查询的最大异或值"""


class Solution:
    def getMaximumXor(self, nums: list[int], maximumBit: int) -> list[int]:
        mask = (1 << maximumBit) - 1
        xor_val = 0
        ans: list[int] = []
        for x in nums:
            xor_val ^= x
            ans.append(xor_val ^ mask)
        ans.reverse()
        return ans


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([0, 1, 1, 3], 2, [0, 3, 2, 3]),
        ([2, 3, 4, 7], 3, [5, 2, 6, 5]),
        ([0, 1, 2, 2, 5, 7], 3, [4, 3, 6, 4, 6, 7]),
    ]
    for i, (nums, max_bit, expected) in enumerate(test_cases):
        result = sol.getMaximumXor(nums, max_bit)
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
