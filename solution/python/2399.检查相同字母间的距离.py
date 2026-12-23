"""2399. 检查相同字母间的距离"""


class Solution:
    def checkDistances(self, s: str, distance: list[int]) -> bool:
        first: dict[str, int] = {}
        for i, ch in enumerate(s):
            if ch in first:
                if i - first[ch] - 1 != distance[ord(ch) - ord("a")]:
                    return False
            else:
                first[ch] = i
        return True


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        (
            "abaccb",
            [
                1,
                3,
                0,
                5,
                0,
                0,
                0,
                0,
                0,
                0,
                0,
                0,
                0,
                0,
                0,
                0,
                0,
                0,
                0,
                0,
                0,
                0,
                0,
                0,
                0,
                0,
            ],
            True,
        ),
        (
            "aa",
            [
                1,
                0,
                0,
                0,
                0,
                0,
                0,
                0,
                0,
                0,
                0,
                0,
                0,
                0,
                0,
                0,
                0,
                0,
                0,
                0,
                0,
                0,
                0,
                0,
                0,
                0,
            ],
            False,
        ),
    ]
    for i, (s, dist, expected) in enumerate(test_cases):
        result = sol.checkDistances(s, dist)
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
