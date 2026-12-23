"""2532. 过桥的时间"""

import heapq


class Solution:
    def findCrossingTime(self, n: int, k: int, time: list[list[int]]) -> int:
        # Sort workers by efficiency: lower efficiency (larger left+right, then larger index) gets priority.
        # In max-heap, store (-priority_key) -> (-(left+right), -i)
        wait_left = [(-(time[i][0] + time[i][2]), -i) for i in range(k)]
        heapq.heapify(wait_left)
        wait_right: list[tuple[int, int]] = []
        work_left: list[tuple[int, int]] = []
        work_right: list[tuple[int, int]] = []

        remain = n
        cur_time = 0

        while remain > 0 or work_right or wait_right:
            while work_left and work_left[0][0] <= cur_time:
                _, i = heapq.heappop(work_left)
                heapq.heappush(wait_left, (-(time[i][0] + time[i][2]), -i))
            while work_right and work_right[0][0] <= cur_time:
                _, i = heapq.heappop(work_right)
                heapq.heappush(wait_right, (-(time[i][0] + time[i][2]), -i))

            if wait_right:
                _, neg_i = heapq.heappop(wait_right)
                i = -neg_i
                cur_time += time[i][2]
                heapq.heappush(work_left, (cur_time + time[i][3], i))
            elif remain > 0 and wait_left:
                _, neg_i = heapq.heappop(wait_left)
                i = -neg_i
                cur_time += time[i][0]
                remain -= 1
                heapq.heappush(work_right, (cur_time + time[i][1], i))
            else:
                next_time = float("inf")
                if work_left:
                    next_time = min(next_time, work_left[0][0])
                if work_right:
                    next_time = min(next_time, work_right[0][0])
                cur_time = int(next_time)

        return cur_time


if __name__ == "__main__":
    solution = Solution()
    test_cases = [
        (1, 3, [[1, 1, 2, 1], [1, 1, 3, 1], [1, 1, 4, 1]], 6),
        (3, 2, [[1, 9, 1, 8], [10, 10, 10, 10]], 50),
    ]
    for idx, (n, k, time, expected) in enumerate(test_cases):
        result = solution.findCrossingTime(n, k, time)
        assert (
            result == expected
        ), f"Case {idx} failed: expected {expected}, got {result}"
    print("All tests passed!")
