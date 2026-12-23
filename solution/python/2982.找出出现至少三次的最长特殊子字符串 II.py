"""2982. 找出出现至少三次的最长特殊子字符串 II"""

from collections import defaultdict


class Solution:
    def maximumLength(self, s: str) -> int:
        groups: dict[str, list[int]] = defaultdict(list)
        cnt = 0
        for i, ch in enumerate(s):
            cnt += 1
            if i + 1 == len(s) or s[i + 1] != ch:
                groups[ch].append(cnt)
                cnt = 0
        ans = 0
        for lens in groups.values():
            lens.sort(reverse=True)
            lens.extend([0, 0])
            ans = max(ans, lens[0] - 2, min(lens[0] - 1, lens[1]), lens[2])
        return ans if ans > 0 else -1


if __name__ == "__main__":
    solution = Solution()
    test_cases = [
        ("aaaa", 2),
        ("abcdef", -1),
        ("abcaba", 1),
    ]
    for idx, (s, expected) in enumerate(test_cases):
        result = solution.maximumLength(s)
        assert (
            result == expected
        ), f"Case {idx} failed: expected {expected}, got {result}"
    print("All tests passed!")
