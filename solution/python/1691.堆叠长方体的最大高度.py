"""1691. 堆叠长方体的最大高度"""


class Solution:
    def maxHeight(self, cuboids: list[list[int]]) -> int:
        for c in cuboids:
            c.sort()
        cuboids.sort()
        n = len(cuboids)
        dp = [c[2] for c in cuboids]
        for i in range(n):
            for j in range(i):
                if (
                    cuboids[j][0] <= cuboids[i][0]
                    and cuboids[j][1] <= cuboids[i][1]
                    and cuboids[j][2] <= cuboids[i][2]
                ):
                    if dp[j] + cuboids[i][2] > dp[i]:
                        dp[i] = dp[j] + cuboids[i][2]
        return max(dp)


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([[50, 45, 20], [95, 37, 53], [45, 23, 12]], 190),
        ([[38, 25, 45], [76, 35, 3]], 76),
        (
            [
                [7, 11, 17],
                [7, 17, 11],
                [11, 7, 17],
                [11, 17, 7],
                [17, 7, 11],
                [17, 11, 7],
            ],
            102,
        ),
    ]
    for i, (cuboids, expected) in enumerate(test_cases):
        result = sol.maxHeight([c[:] for c in cuboids])
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
