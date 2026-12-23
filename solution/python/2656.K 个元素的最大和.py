"""2656. K 个元素的最大和"""


class Solution:
    def maximizeSum(self, nums: list[int], k: int) -> int:
        m = max(nums)
        return m * k + k * (k - 1) // 2


if __name__ == "__main__":
    solution = Solution()
    test_cases = [
        ([1, 2, 3, 4, 5], 3, 18),
        ([5, 5, 5], 2, 11),
    ]
    for idx, (nums, k, expected) in enumerate(test_cases):
        result = solution.maximizeSum(nums, k)
        assert (
            result == expected
        ), f"Case {idx} failed: expected {expected}, got {result}"
    print("All tests passed!")
