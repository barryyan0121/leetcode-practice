"""2865. 美丽塔 I"""


class Solution:
    def maximumSumOfHeights(self, maxHeights: list[int]) -> int:
        n = len(maxHeights)
        ans = 0
        for peak in range(n):
            total = maxHeights[peak]
            cur = maxHeights[peak]
            for i in range(peak - 1, -1, -1):
                cur = min(cur, maxHeights[i])
                total += cur
            cur = maxHeights[peak]
            for i in range(peak + 1, n):
                cur = min(cur, maxHeights[i])
                total += cur
            ans = max(ans, total)
        return ans


if __name__ == "__main__":
    solution = Solution()
    test_cases = [
        ([5, 3, 4, 1, 1], 13),
        ([6, 5, 3, 9, 2, 7], 22),
        ([3, 2, 5, 5, 2, 3], 18),
    ]
    for idx, (maxHeights, expected) in enumerate(test_cases):
        result = solution.maximumSumOfHeights(maxHeights)
        assert (
            result == expected
        ), f"Case {idx} failed: expected {expected}, got {result}"
    print("All tests passed!")
