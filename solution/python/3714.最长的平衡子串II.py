"""3714. 最长的平衡子串II"""


class Solution:
    def longestBalanced(self, s: str) -> int:
        n = len(s)
        ans = 1

        # Case 1: 1 distinct character
        run = 1
        for i in range(1, n):
            if s[i] == s[i - 1]:
                run += 1
                if run > ans:
                    ans = run
            else:
                run = 1

        # Case 2: 2 distinct characters
        for c1, c2, forbid in (("a", "b", "c"), ("a", "c", "b"), ("b", "c", "a")):
            first = {0: -1}
            diff = 0
            for i, ch in enumerate(s):
                if ch == forbid:
                    first = {0: i}
                    diff = 0
                else:
                    diff += 1 if ch == c1 else -1
                    if diff in first:
                        length = i - first[diff]
                        if length > ans:
                            ans = length
                    else:
                        first[diff] = i

        # Case 3: all 3 distinct characters
        first3 = {(0, 0): -1}
        ca = cb = cc = 0
        for i, ch in enumerate(s):
            if ch == "a":
                ca += 1
            elif ch == "b":
                cb += 1
            else:
                cc += 1
            key = (ca - cb, ca - cc)
            if key in first3:
                length = i - first3[key]
                if length > ans:
                    ans = length
            else:
                first3[key] = i

        return ans


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ("abbac", 4),
        ("aabcc", 3),
        ("aba", 2),
        ("abcabc", 6),
    ]
    for i, (s, expected) in enumerate(test_cases):
        result = sol.longestBalanced(s)
        assert result == expected, f"Case {i} failed: expected {expected}, got {result}"
    print(f"All {len(test_cases)} test cases passed!")
