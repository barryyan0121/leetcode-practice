"""3774. 最大和最小K个元素的绝对差"""


class Solution:
    def absDifference(self, nums: list[int], k: int) -> int:
        arr = sorted(nums)
        return sum(arr[-k:]) - sum(arr[:k])


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([5, 2, 2, 4], 2, 5),
        ([100], 1, 0),
        ([1, 2, 3, 4, 5], 3, 6),
    ]
    for idx, (nums, k, expected) in enumerate(test_cases):
        result = sol.absDifference(nums, k)
        assert (
            result == expected
        ), f"Case {idx} failed: got {result}, expected {expected}"
    print("All test cases passed!")
