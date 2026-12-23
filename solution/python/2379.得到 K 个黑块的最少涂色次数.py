"""2379. 得到 K 个黑块的最少涂色次数"""


class Solution:
    def minimumRecolors(self, blocks: str, k: int) -> int:
        whites = blocks[:k].count("W")
        ans = whites
        for i in range(k, len(blocks)):
            if blocks[i] == "W":
                whites += 1
            if blocks[i - k] == "W":
                whites -= 1
            if whites < ans:
                ans = whites
        return ans


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ("WBBWWBBWBW", 7, 3),
        ("WBWBBBW", 2, 0),
    ]
    for i, (blocks, k, expected) in enumerate(test_cases):
        result = sol.minimumRecolors(blocks, k)
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
