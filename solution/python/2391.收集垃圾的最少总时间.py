"""2391. 收集垃圾的最少总时间"""


class Solution:
    def garbageCollection(self, garbage: list[str], travel: list[int]) -> int:
        ans = sum(len(g) for g in garbage)
        last: dict[str, int] = {}
        for i, g in enumerate(garbage):
            for ch in g:
                last[ch] = i
        prefix = [0]
        for t in travel:
            prefix.append(prefix[-1] + t)
        for idx in last.values():
            ans += prefix[idx]
        return ans


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        (["G", "P", "GP", "GG"], [2, 4, 3], 21),
        (["MMM", "PGM", "GP"], [3, 10], 37),
    ]
    for i, (garbage, travel, expected) in enumerate(test_cases):
        result = sol.garbageCollection(garbage, travel)
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
