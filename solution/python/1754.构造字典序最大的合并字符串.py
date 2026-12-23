"""1754. 构造字典序最大的合并字符串"""


class Solution:
    def largestMerge(self, word1: str, word2: str) -> str:
        i = j = 0
        n1, n2 = len(word1), len(word2)
        res: list[str] = []
        while i < n1 and j < n2:
            if word1[i:] > word2[j:]:
                res.append(word1[i])
                i += 1
            else:
                res.append(word2[j])
                j += 1
        res.append(word1[i:])
        res.append(word2[j:])
        return "".join(res)


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ("cabaa", "bcaaa", "cbcabaaaaa"),
        ("abcabc", "abdcaba", "abdcabcabcaba"),
    ]
    for i, (word1, word2, expected) in enumerate(test_cases):
        result = sol.largestMerge(word1, word2)
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
