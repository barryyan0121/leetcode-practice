"""3659. 数组元素分组"""

from collections import Counter


class Solution:
    def partitionArray(self, nums: list[int], k: int) -> bool:
        groups, rem = divmod(len(nums), k)
        if rem != 0:
            return False
        return max(Counter(nums).values()) <= groups


if __name__ == "__main__":
    solution = Solution()
    test_cases = [
        ([1, 2, 3, 4], 2, True),
        ([3, 5, 2, 2], 2, True),
        ([1, 5, 2, 3], 3, False),
    ]
    for idx, (nums, k, expected) in enumerate(test_cases):
        result = solution.partitionArray(nums, k)
        assert (
            result == expected
        ), f"Case {idx} failed: expected {expected}, got {result}"
    print("All tests passed!")
