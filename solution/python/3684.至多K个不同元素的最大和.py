"""3684. 至多K个不同元素的最大和"""


class Solution:
    def maxKDistinct(self, nums: list[int], k: int) -> list[int]:
        return sorted(set(nums), reverse=True)[:k]


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([84, 93, 100, 77, 90], 3, [100, 93, 90]),
        ([84, 93, 100, 77, 93], 3, [100, 93, 84]),
        ([1, 1, 1, 2, 2, 2], 6, [2, 1]),
    ]
    for i, (nums, k, expected) in enumerate(test_cases):
        result = sol.maxKDistinct(nums, k)
        assert result == expected, f"Case {i} failed: expected {expected}, got {result}"
    print(f"All {len(test_cases)} test cases passed!")
