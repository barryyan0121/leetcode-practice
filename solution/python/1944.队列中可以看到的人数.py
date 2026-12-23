"""1944. 队列中可以看到的人数"""


class Solution:
    def canSeePersonsCount(self, heights: list[int]) -> list[int]:
        n = len(heights)
        ans = [0] * n
        stack: list[int] = []
        for i in range(n - 1, -1, -1):
            h = heights[i]
            seen = 0
            while stack and stack[-1] < h:
                stack.pop()
                seen += 1
            if stack:
                seen += 1
            ans[i] = seen
            stack.append(h)
        return ans


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([10, 6, 8, 5, 11, 9], [3, 1, 2, 1, 1, 0]),
        ([5, 1, 2, 3, 10], [4, 1, 1, 1, 0]),
    ]
    for i, (heights, expected) in enumerate(test_cases):
        result = sol.canSeePersonsCount(heights)
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
