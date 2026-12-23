"""3635. 最早完成陆地和水上游乐设施的时间 II"""


class Solution:
    def earliestFinishTime(
        self,
        landStartTime: list[int],
        landDuration: list[int],
        waterStartTime: list[int],
        waterDuration: list[int],
    ) -> int:
        def calc(s1: list[int], d1: list[int], s2: list[int], d2: list[int]) -> int:
            first_end = min(a + t for a, t in zip(s1, d1))
            return min(max(a, first_end) + t for a, t in zip(s2, d2))

        return min(
            calc(landStartTime, landDuration, waterStartTime, waterDuration),
            calc(waterStartTime, waterDuration, landStartTime, landDuration),
        )


if __name__ == "__main__":
    solution = Solution()
    test_cases = [
        ([2, 8], [4, 1], [6], [3], 9),
        ([5], [3], [1], [10], 14),
    ]
    for idx, (ls, ld, ws, wd, expected) in enumerate(test_cases):
        result = solution.earliestFinishTime(ls, ld, ws, wd)
        assert (
            result == expected
        ), f"Case {idx} failed: expected {expected}, got {result}"
    print("All tests passed!")
