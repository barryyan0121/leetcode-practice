"""1576. 替换所有的问号"""


class Solution:
    def modifyString(self, s: str) -> str:
        chars = list(s)
        n = len(chars)
        for i in range(n):
            if chars[i] == "?":
                for cand in ("a", "b", "c"):
                    if (i > 0 and chars[i - 1] == cand) or (
                        i + 1 < n and chars[i + 1] == cand
                    ):
                        continue
                    chars[i] = cand
                    break
        return "".join(chars)


if __name__ == "__main__":
    test_cases = [
        ("?zs", True),
        ("ubv?w", True),
        ("??yw?ipkj?", True),
    ]
    for _, (s, expected) in enumerate(test_cases):
        res = Solution().modifyString(s)
        valid = (
            len(res) == len(s)
            and "?" not in res
            and all(res[i] != res[i + 1] for i in range(len(res) - 1))
            and all(s[i] == "?" or s[i] == res[i] for i in range(len(s)))
        )
        assert valid == expected
