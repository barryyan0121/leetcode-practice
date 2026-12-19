"""1684. 统计一致字符串的数目"""


class Solution:
    def countConsistentStrings(self, allowed: str, words: list[str]) -> int:
        allowed_set = set(allowed)
        return sum(1 for w in words if set(w) <= allowed_set)


if __name__ == "__main__":
    test_cases = [
        (("ab", ["ad", "bd", "aaab", "baa", "badab"]), 2),
        (("abc", ["a", "b", "c", "ab", "ac", "bc", "abc"]), 7),
        (("cad", ["cc", "acd", "b", "ba", "bac", "bad", "ac", "d"]), 4),
    ]
    for _, (args, expected) in enumerate(test_cases):
        assert Solution().countConsistentStrings(*args) == expected
