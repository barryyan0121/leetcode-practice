"""3412. 计算字符串的镜像分数"""


class Solution:
    def calculateScore(self, s: str) -> int:
        stacks: list[list[int]] = [[] for _ in range(26)]
        ans = 0
        for i, ch in enumerate(s):
            c = ord(ch) - ord("a")
            mirror = 25 - c
            if stacks[mirror]:
                ans += i - stacks[mirror].pop()
            else:
                stacks[c].append(i)
        return ans


if __name__ == "__main__":
    solution = Solution()
    test_cases = [
        ("aczzx", 5),
        ("abcdef", 0),
    ]
    for idx, (s, expected) in enumerate(test_cases):
        result = solution.calculateScore(s)
        assert (
            result == expected
        ), f"Case {idx} failed: expected {expected}, got {result}"
    print("All tests passed!")
