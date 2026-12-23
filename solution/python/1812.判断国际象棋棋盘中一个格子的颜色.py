"""1812. 判断国际象棋棋盘中一个格子的颜色"""


class Solution:
    def squareIsWhite(self, coordinates: str) -> bool:
        return (ord(coordinates[0]) - ord("a") + int(coordinates[1])) % 2 == 0


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ("a1", False),
        ("h3", True),
        ("c7", False),
    ]
    for i, (coords, expected) in enumerate(test_cases):
        result = sol.squareIsWhite(coords)
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
