"""2828. 判别首字母缩略词"""


class Solution:
    def isAcronym(self, words: list[str], s: str) -> bool:
        return len(words) == len(s) and all(w[0] == c for w, c in zip(words, s))


if __name__ == "__main__":
    solution = Solution()
    test_cases = [
        (["alice", "bob", "charlie"], "abc", True),
        (["an", "apple"], "a", False),
        (["never", "gonna", "give", "up", "on", "you"], "ngguoy", True),
    ]
    for idx, (words, s, expected) in enumerate(test_cases):
        result = solution.isAcronym(words, s)
        assert (
            result == expected
        ), f"Case {idx} failed: expected {expected}, got {result}"
    print("All tests passed!")
