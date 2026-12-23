"""2866. 美丽塔 II"""


class Solution:
    def maximumSumOfHeights(self, maxHeights: list[int]) -> int:
        n = len(maxHeights)
        pref = [0] * n
        stack: list[int] = []
        for i, h in enumerate(maxHeights):
            while stack and maxHeights[stack[-1]] > h:
                stack.pop()
            if stack:
                prev = stack[-1]
                pref[i] = pref[prev] + h * (i - prev)
            else:
                pref[i] = h * (i + 1)
            stack.append(i)

        suf = [0] * n
        stack.clear()
        for i in range(n - 1, -1, -1):
            h = maxHeights[i]
            while stack and maxHeights[stack[-1]] > h:
                stack.pop()
            if stack:
                nxt = stack[-1]
                suf[i] = suf[nxt] + h * (nxt - i)
            else:
                suf[i] = h * (n - i)
            stack.append(i)

        return max(pref[i] + suf[i] - maxHeights[i] for i in range(n))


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
