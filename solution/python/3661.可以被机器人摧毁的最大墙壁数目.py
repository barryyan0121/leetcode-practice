"""3661. 可以被机器人摧毁的最大墙壁数目"""

from bisect import bisect_left, bisect_right


class Solution:
    def maxWalls(self, robots: list[int], distance: list[int], walls: list[int]) -> int:
        pairs = sorted(zip(robots, distance))
        walls.sort()
        n = len(pairs)

        def count_range(lo: int, hi: int) -> int:
            if lo > hi:
                return 0
            return bisect_right(walls, hi) - bisect_left(walls, lo)

        # dp_l: max walls destroyed up to robot i when robot i fires LEFT
        # dp_r: max walls destroyed up to robot i when robot i fires RIGHT
        dp_l = count_range(pairs[0][0] - pairs[0][1], pairs[0][0])
        dp_r = 0

        for i in range(1, n):
            prev_pos, prev_dist = pairs[i - 1]
            cur_pos, cur_dist = pairs[i]

            prev_r_end = min(prev_pos + prev_dist, cur_pos - 1)
            cur_l_start = max(cur_pos - cur_dist, prev_pos + 1)

            # Walls in [prev_pos, prev_r_end] when prev fires right
            prev_r_walls = count_range(prev_pos, prev_r_end)
            # Walls in [cur_l_start, cur_pos] when cur fires left
            cur_l_walls = count_range(cur_l_start, cur_pos)
            # Overlap between prev right and cur left
            overlap = count_range(cur_l_start, prev_r_end)

            new_dp_l = max(
                dp_l + cur_l_walls,
                dp_r + prev_r_walls + cur_l_walls - overlap,
            )
            new_dp_r = max(dp_l, dp_r + prev_r_walls)
            dp_l, dp_r = new_dp_l, new_dp_r

        last_pos, last_dist = pairs[-1]
        last_r_walls = count_range(last_pos, last_pos + last_dist)
        return max(dp_l, dp_r + last_r_walls)


if __name__ == "__main__":
    solution = Solution()
    test_cases = [
        ([4], [3], [1, 10], 1),
        ([10, 2], [5, 1], [5, 2, 7], 3),
        ([1, 2], [100, 1], [10], 0),
    ]
    for idx, (robots, distance, walls, expected) in enumerate(test_cases):
        result = solution.maxWalls(robots[:], distance[:], walls[:])
        assert (
            result == expected
        ), f"Case {idx} failed: expected {expected}, got {result}"
    print("All tests passed!")
