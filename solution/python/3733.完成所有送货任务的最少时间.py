"""3733. 完成所有送货任务的最少时间"""

from math import lcm


class Solution:
    def minimumTime(self, d: list[int], r: list[int]) -> int:
        d1, d2 = d
        r1, r2 = r
        l = lcm(r1, r2)

        def ok(t: int) -> bool:
            return (
                t - t // r1 >= d1
                and t - t // r2 >= d2
                and t - t // l >= d1 + d2
            )

        lo, hi = d1 + d2, (d1 + d2) * 2 + 10
        while not ok(hi):
            hi *= 2
        while lo < hi:
            mid = (lo + hi) // 2
            if ok(mid):
                hi = mid
            else:
                lo = mid + 1
        return lo


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([3, 1], [2, 3], 5),
        ([1, 3], [2, 2], 7),
        ([2, 1], [3, 4], 3),
    ]
    for i, (d, r, expected) in enumerate(test_cases):
        result = sol.minimumTime(d, r)
        assert result == expected, f"Case {i} failed: expected {expected}, got {result}"
    print(f"All {len(test_cases)} test cases passed!")
