"""2682. 找出转圈游戏输家"""


class Solution:
    def circularGameLosers(self, n: int, k: int) -> list[int]:
        visited = [False] * n
        cur = 0
        step = 1
        while not visited[cur]:
            visited[cur] = True
            cur = (cur + step * k) % n
            step += 1
        return [i + 1 for i in range(n) if not visited[i]]


if __name__ == "__main__":
    solution = Solution()
    test_cases = [
        (5, 2, [4, 5]),
        (4, 4, [2, 3, 4]),
    ]
    for idx, (n, k, expected) in enumerate(test_cases):
        result = solution.circularGameLosers(n, k)
        assert (
            result == expected
        ), f"Case {idx} failed: expected {expected}, got {result}"
    print("All tests passed!")
