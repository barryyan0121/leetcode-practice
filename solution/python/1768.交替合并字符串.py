"""1768. 交替合并字符串"""


class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        res: list[str] = []
        n1, n2 = len(word1), len(word2)
        for i in range(max(n1, n2)):
            if i < n1:
                res.append(word1[i])
            if i < n2:
                res.append(word2[i])
        return "".join(res)


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ("abc", "pqr", "apbqcr"),
        ("ab", "pqrs", "apbqrs"),
        ("abcd", "pq", "apbqcd"),
    ]
    for i, (w1, w2, expected) in enumerate(test_cases):
        result = sol.mergeAlternately(w1, w2)
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
