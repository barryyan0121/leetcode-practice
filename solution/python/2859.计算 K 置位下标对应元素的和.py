"""2859. 计算 K 置位下标对应元素的和"""


class Solution:
    def sumIndicesWithKSetBits(self, nums: list[int], k: int) -> int:
        return sum(x for i, x in enumerate(nums) if i.bit_count() == k)


if __name__ == "__main__":
    solution = Solution()
    test_cases = [
        ([5, 10, 1, 5, 2], 1, 13),
        ([4, 3, 2, 1], 2, 1),
    ]
    for idx, (nums, k, expected) in enumerate(test_cases):
        result = solution.sumIndicesWithKSetBits(nums, k)
        assert (
            result == expected
        ), f"Case {idx} failed: expected {expected}, got {result}"
    print("All tests passed!")
