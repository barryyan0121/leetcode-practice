"""2736. 最大和查询"""

from bisect import bisect_left


class Solution:
    def maximumSumQueries(
        self, nums1: list[int], nums2: list[int], queries: list[list[int]]
    ) -> list[int]:
        pairs = sorted(zip(nums1, nums2), reverse=True)
        ans = [-1] * len(queries)
        stack: list[tuple[int, int]] = (
            []
        )  # (y, x + y), y strictly inc, x+y strictly dec
        j = 0
        for q_idx, (x, y) in sorted(
            enumerate(queries), key=lambda item: item[1][0], reverse=True
        ):
            while j < len(pairs) and pairs[j][0] >= x:
                a, b = pairs[j]
                s = a + b
                while stack and stack[-1][1] <= s:
                    stack.pop()
                if not stack or stack[-1][0] < b:
                    stack.append((b, s))
                j += 1
            pos = bisect_left(stack, (y, 0))
            if pos < len(stack):
                ans[q_idx] = stack[pos][1]
        return ans


if __name__ == "__main__":
    solution = Solution()
    test_cases = [
        ([4, 3, 1, 2], [2, 4, 9, 5], [[4, 1], [1, 3], [2, 5]], [6, 10, 7]),
        ([3, 2, 5], [2, 3, 4], [[4, 4], [3, 2], [1, 1]], [9, 9, 9]),
        ([2, 1], [2, 3], [[3, 3]], [-1]),
    ]
    for idx, (nums1, nums2, queries, expected) in enumerate(test_cases):
        result = solution.maximumSumQueries(nums1, nums2, queries)
        assert (
            result == expected
        ), f"Case {idx} failed: expected {expected}, got {result}"
    print("All tests passed!")
