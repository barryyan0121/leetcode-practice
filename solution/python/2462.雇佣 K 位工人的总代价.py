"""2462. 雇佣 K 位工人的总代价"""

import heapq


class Solution:
    def totalCost(self, costs: list[int], k: int, candidates: int) -> int:
        n = len(costs)
        if candidates * 2 + k > n:
            return sum(sorted(costs)[:k])

        left_heap = costs[:candidates]
        right_heap = costs[n - candidates :]
        heapq.heapify(left_heap)
        heapq.heapify(right_heap)
        left = candidates
        right = n - 1 - candidates

        total = 0
        for _ in range(k):
            if left_heap[0] <= right_heap[0]:
                total += heapq.heappop(left_heap)
                heapq.heappush(left_heap, costs[left])
                left += 1
            else:
                total += heapq.heappop(right_heap)
                heapq.heappush(right_heap, costs[right])
                right -= 1
        return total


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([17, 12, 10, 2, 7, 2, 11, 20, 8], 3, 4, 11),
        ([1, 2, 4, 1], 3, 3, 4),
    ]
    for i, (costs, k, cand, expected) in enumerate(test_cases):
        result = sol.totalCost(costs, k, cand)
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
