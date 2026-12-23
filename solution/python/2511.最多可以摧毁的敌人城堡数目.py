"""2511. 最多可以摧毁的敌人城堡数目"""


class Solution:
    def captureForts(self, forts: list[int]) -> int:
        ans = 0
        prev = -1
        for i, v in enumerate(forts):
            if v != 0:
                if prev != -1 and forts[prev] == -v:
                    if i - prev - 1 > ans:
                        ans = i - prev - 1
                prev = i
        return ans


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([1, 0, 0, -1, 0, 0, 0, 0, 1], 4),
        ([0, 0, 1, -1], 0),
    ]
    for i, (forts, expected) in enumerate(test_cases):
        result = sol.captureForts(forts)
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
