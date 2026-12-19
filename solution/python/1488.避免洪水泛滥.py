"""1488. 避免洪水泛滥"""

from bisect import bisect_right


class Solution:
    def avoidFlood(self, rains: list[int]) -> list[int]:
        ans = [1] * len(rains)
        sunny: list[int] = []
        last_rain: dict[int, int] = {}

        for i, lake in enumerate(rains):
            if lake == 0:
                sunny.append(i)
            else:
                ans[i] = -1
                if lake in last_rain:
                    idx = bisect_right(sunny, last_rain[lake])
                    if idx == len(sunny):
                        return []
                    dry_day = sunny.pop(idx)
                    ans[dry_day] = lake
                last_rain[lake] = i

        return ans


if __name__ == "__main__":
    test_cases = [
        ([1, 2, 3, 4], [-1, -1, -1, -1]),
        ([1, 2, 0, 0, 2, 1], [-1, -1, 2, 1, -1, -1]),
        ([1, 2, 0, 1, 2], []),
    ]
    for _, (rains, expected) in enumerate(test_cases):
        assert Solution().avoidFlood(rains) == expected
