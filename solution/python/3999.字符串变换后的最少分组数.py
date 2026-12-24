"""3999. 字符串变换后的最少分组数"""

from typing import List


class Solution:
    def minimumGroups(self, words: List[str]) -> int:
        def min_rotation(s: str) -> str:
            n = len(s)
            if n <= 1:
                return s
            ss = s + s
            i, j, k = 0, 1, 0
            while i < n and j < n and k < n:
                a, b = ss[i + k], ss[j + k]
                if a == b:
                    k += 1
                else:
                    if a > b:
                        i += k + 1
                    else:
                        j += k + 1
                    if i == j:
                        j += 1
                    k = 0
            start = min(i, j)
            return ss[start : start + n]

        groups: set[tuple[str, str]] = set()
        for w in words:
            groups.add((min_rotation(w[0::2]), min_rotation(w[1::2])))
        return len(groups)


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        (["ntgwz", "zwntg"], 1),
        (["abc", "cab", "bac", "acb", "bca", "cba"], 3),
        (["leet", "abb", "bab", "deed", "edde", "code", "bba"], 5),
    ]
    for idx, (words, expected) in enumerate(test_cases):
        result = sol.minimumGroups(words)
        assert (
            result == expected
        ), f"Case {idx} failed: got {result}, expected {expected}"
    print("All test cases passed!")
