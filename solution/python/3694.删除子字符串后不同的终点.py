"""3694. 删除子字符串后不同的终点"""


class Solution:
    def distinctPoints(self, s: str, k: int) -> int:
        n = len(s)
        fx = [0] * (n + 1)
        fy = [0] * (n + 1)
        x = y = 0
        for i, c in enumerate(s, 1):
            if c == "U":
                y += 1
            elif c == "D":
                y -= 1
            elif c == "L":
                x -= 1
            else:
                x += 1
            fx[i] = x
            fy[i] = y

        points = set()
        for i in range(k, n + 1):
            px = x - (fx[i] - fx[i - k])
            py = y - (fy[i] - fy[i - k])
            points.add((px, py))
        return len(points)


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ("LUL", 1, 2),
        ("UDLR", 4, 1),
        ("UU", 1, 1),
    ]
    for i, (s, k, expected) in enumerate(test_cases):
        result = sol.distinctPoints(s, k)
        assert result == expected, f"Case {i} failed: expected {expected}, got {result}"
    print(f"All {len(test_cases)} test cases passed!")
