"""2810. 故障键盘"""


class Solution:
    def finalString(self, s: str) -> str:
        res: list[str] = []
        for ch in s:
            if ch == "i":
                res.reverse()
            else:
                res.append(ch)
        return "".join(res)


if __name__ == "__main__":
    solution = Solution()
    test_cases = [
        ("string", "rtsng"),
        ("poiinter", "ponter"),
    ]
    for idx, (s, expected) in enumerate(test_cases):
        result = solution.finalString(s)
        assert (
            result == expected
        ), f"Case {idx} failed: expected {expected}, got {result}"
    print("All tests passed!")
