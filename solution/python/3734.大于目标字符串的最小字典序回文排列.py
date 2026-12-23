"""3734. 大于目标字符串的最小字典序回文排列"""

from collections import Counter


class Solution:
    def lexPalindromicPermutation(self, s: str, target: str) -> str:
        cnt = Counter(s)
        odd_chars = [ch for ch, c in cnt.items() if c % 2 == 1]
        if len(odd_chars) > 1:
            return ""

        mid = odd_chars[0] if odd_chars else ""
        half_cnt = [cnt[chr(ord("a") + i)] // 2 for i in range(26)]
        n = len(s)
        m = n // 2

        # Check how far target[:m] can be matched with half_cnt
        rem = half_cnt[:]
        match_len = 0
        for i in range(m):
            idx = ord(target[i]) - ord("a")
            if rem[idx] > 0:
                rem[idx] -= 1
                match_len = i + 1
            else:
                break

        # Case 1: exact match of first half
        if match_len == m:
            cand = target[:m] + mid + target[:m][::-1]
            if cand > target:
                return cand

        # Case 2: backtrack from largest possible prefix i where we place a char > target[i]
        # Recompute rem up to match_len
        for i in range(min(match_len, m - 1), -1, -1):
            if i < match_len:
                rem[ord(target[i]) - ord("a")] += 1
            t_idx = ord(target[i]) - ord("a")
            for c_idx in range(t_idx + 1, 26):
                if rem[c_idx] > 0:
                    rem[c_idx] -= 1
                    rest = []
                    for k in range(26):
                        if rem[k]:
                            rest.append(chr(ord("a") + k) * rem[k])
                    half = target[:i] + chr(ord("a") + c_idx) + "".join(rest)
                    return half + mid + half[::-1]

        return ""


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ("baba", "abba", "baab"),
        ("baba", "bbaa", ""),
        ("abc", "abb", ""),
        ("aac", "abb", "aca"),
    ]
    for i, (s, target, expected) in enumerate(test_cases):
        result = sol.lexPalindromicPermutation(s, target)
        assert result == expected, f"Case {i} failed: expected {expected}, got {result}"
    print(f"All {len(test_cases)} test cases passed!")
