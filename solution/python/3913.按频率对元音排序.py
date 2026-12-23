"""3913. 按频率对元音排序"""


class Solution:
    def sortVowels(self, s: str) -> str:
        vowels = set("aeiou")
        freq: dict[str, int] = {}
        first: dict[str, int] = {}
        for i, ch in enumerate(s):
            if ch in vowels:
                freq[ch] = freq.get(ch, 0) + 1
                if ch not in first:
                    first[ch] = i

        order = sorted(freq.keys(), key=lambda ch: (-freq[ch], first[ch]))
        pool: list[str] = []
        for ch in order:
            pool.extend([ch] * freq[ch])

        res = list(s)
        j = 0
        for i, ch in enumerate(res):
            if ch in vowels:
                res[i] = pool[j]
                j += 1
        return "".join(res)


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ("leetcode", "leetcedo"),
        ("aeiaaioooa", "aaaaoooiie"),
        ("baeiou", "baeiou"),
    ]
    for idx, (s, expected) in enumerate(test_cases):
        result = sol.sortVowels(s)
        assert (
            result == expected
        ), f"Case {idx} failed: got {result}, expected {expected}"
    print("All test cases passed!")
