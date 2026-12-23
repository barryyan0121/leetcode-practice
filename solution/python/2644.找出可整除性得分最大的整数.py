"""2644. 找出可整除性得分最大的整数"""


class Solution:
    def maxDivScore(self, nums: list[int], divisors: list[int]) -> int:
        best_score = -1
        best_div = 0
        for d in divisors:
            score = sum(1 for x in nums if x % d == 0)
            if score > best_score or (score == best_score and d < best_div):
                best_score = score
                best_div = d
        return best_div


if __name__ == "__main__":
    solution = Solution()
    test_cases = [
        ([4, 7, 9, 3, 9], [5, 2, 3], 3),
        ([20, 14, 21, 10], [5, 7, 5], 5),
        ([12], [10, 16], 10),
    ]
    for idx, (nums, divisors, expected) in enumerate(test_cases):
        result = solution.maxDivScore(nums, divisors)
        assert (
            result == expected
        ), f"Case {idx} failed: expected {expected}, got {result}"
    print("All tests passed!")
