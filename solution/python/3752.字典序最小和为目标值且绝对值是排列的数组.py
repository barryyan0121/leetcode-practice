"""3752. 字典序最小和为目标值且绝对值是排列的数组"""


class Solution:
    def lexSmallestNegatedPerm(self, n: int, target: int) -> list[int]:
        total = n * (n + 1) // 2
        diff = total - target
        if diff < 0 or diff % 2 != 0 or diff > 2 * total:
            return []

        need = diff // 2
        neg: list[int] = []
        pos: list[int] = []
        for x in range(n, 0, -1):
            if x <= need:
                neg.append(-x)
                need -= x
            else:
                pos.append(x)

        if need != 0:
            return []
        pos.reverse()
        return neg + pos


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        (3, 0, [-3, 1, 2]),
        (1, 10000000000, []),
        (1, -1, [-1]),
    ]
    for i, (n, target, expected) in enumerate(test_cases):
        result = sol.lexSmallestNegatedPerm(n, target)
        assert result == expected, f"Case {i} failed: expected {expected}, got {result}"
    print(f"All {len(test_cases)} test cases passed!")
