"""2389. 和有限的最长子序列"""

from bisect import bisect_right


class Solution:
    def answerQueries(self, nums: list[int], queries: list[int]) -> list[int]:
        nums.sort()
        prefix: list[int] = []
        s = 0
        for x in nums:
            s += x
            prefix.append(s)
        return [bisect_right(prefix, q) for q in queries]


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([4, 5, 2, 1], [3, 10, 21], [2, 3, 4]),
        ([2, 3, 4, 5], [1], [0]),
    ]
    for i, (nums, queries, expected) in enumerate(test_cases):
        result = sol.answerQueries(nums[:], queries)
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
