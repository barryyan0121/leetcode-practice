"""1851. 包含每个查询的最小区间"""

import heapq


class Solution:
    def minInterval(self, intervals: list[list[int]], queries: list[int]) -> list[int]:
        intervals.sort()
        indexed_queries = sorted(enumerate(queries), key=lambda x: x[1])
        heap: list[tuple[int, int]] = []
        ans = [-1] * len(queries)
        i = 0
        n = len(intervals)

        for q_idx, q in indexed_queries:
            while i < n and intervals[i][0] <= q:
                l, r = intervals[i]
                heapq.heappush(heap, (r - l + 1, r))
                i += 1
            while heap and heap[0][1] < q:
                heapq.heappop(heap)
            if heap:
                ans[q_idx] = heap[0][0]
        return ans


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([[1, 4], [2, 4], [3, 6], [4, 4]], [2, 3, 4, 5], [3, 3, 1, 4]),
        ([[2, 3], [2, 5], [1, 8], [20, 25]], [2, 19, 5, 22], [2, -1, 4, 6]),
    ]
    for i, (intervals, queries, expected) in enumerate(test_cases):
        result = sol.minInterval([iv[:] for iv in intervals], queries)
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
