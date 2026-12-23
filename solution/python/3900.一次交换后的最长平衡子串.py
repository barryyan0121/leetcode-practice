"""3900. 一次交换后的最长平衡子串"""


class Solution:
    def longestBalanced(self, s: str) -> int:
        total0 = s.count("0")
        total1 = len(s) - total0
        first: dict[int, int] = {0: 0}
        second: dict[int, int] = {}

        pref = 0
        ans = 0
        for r, ch in enumerate(s, 1):
            pref += 1 if ch == "1" else -1

            if pref in first:
                ans = max(ans, r - first[pref])

            if pref - 2 in first:
                l = first[pref - 2]
                if (r - l - 2) // 2 < total0:
                    ans = max(ans, r - l)
                elif pref - 2 in second:
                    ans = max(ans, r - second[pref - 2])

            if pref + 2 in first:
                l = first[pref + 2]
                if (r - l - 2) // 2 < total1:
                    ans = max(ans, r - l)
                elif pref + 2 in second:
                    ans = max(ans, r - second[pref + 2])

            if pref not in first:
                first[pref] = r
            elif pref not in second:
                second[pref] = r

        return ans


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ("100001", 4),
        ("111", 0),
        ("0011", 4),
        ("110000", 4),
        ("01010", 4),
    ]
    for idx, (s, expected) in enumerate(test_cases):
        result = sol.longestBalanced(s)
        assert (
            result == expected
        ), f"Case {idx} failed: got {result}, expected {expected}"
    print("All test cases passed!")
