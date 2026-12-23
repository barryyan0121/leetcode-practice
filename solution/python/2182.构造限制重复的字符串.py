"""2182. 构造限制重复的字符串"""


class Solution:
    def repeatLimitedString(self, s: str, repeatLimit: int) -> str:
        cnt = [0] * 26
        for ch in s:
            cnt[ord(ch) - ord("a")] += 1

        res: list[str] = []
        i = 25
        while i >= 0:
            if cnt[i] == 0:
                i -= 1
                continue
            use = min(cnt[i], repeatLimit)
            res.append(chr(ord("a") + i) * use)
            cnt[i] -= use
            if cnt[i] > 0:
                j = i - 1
                while j >= 0 and cnt[j] == 0:
                    j -= 1
                if j < 0:
                    break
                res.append(chr(ord("a") + j))
                cnt[j] -= 1
        return "".join(res)


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ("cczazcc", 3, "zzcccac"),
        ("aababab", 2, "bbabaa"),
    ]
    for i, (s, limit, expected) in enumerate(test_cases):
        result = sol.repeatLimitedString(s, limit)
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
