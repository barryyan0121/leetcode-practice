"""1542. 找出最长的超赞子字符串"""


class Solution:
    def longestAwesome(self, s: str) -> int:
        first_seen: dict[int, int] = {0: -1}
        mask = 0
        best = 0
        for i, ch in enumerate(s):
            mask ^= 1 << (ord(ch) - ord("0"))
            if mask in first_seen:
                best = max(best, i - first_seen[mask])
            else:
                first_seen[mask] = i
            for bit in range(10):
                target = mask ^ (1 << bit)
                if target in first_seen:
                    best = max(best, i - first_seen[target])
        return best


if __name__ == "__main__":
    test_cases = [
        ("3242415", 5),
        ("12345678", 1),
        ("213123", 6),
        ("00", 2),
    ]
    for _, (s, expected) in enumerate(test_cases):
        assert Solution().longestAwesome(s) == expected
