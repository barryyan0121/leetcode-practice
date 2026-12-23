"""2698. 求一个整数的惩罚数"""


class Solution:
    def punishmentNumber(self, n: int) -> int:
        def can_partition(s: str, target: int, start: int) -> bool:
            if start == len(s):
                return target == 0
            val = 0
            for end in range(start, len(s)):
                val = val * 10 + int(s[end])
                if val > target:
                    break
                if can_partition(s, target - val, end + 1):
                    return True
            return False

        ans = 0
        for i in range(1, n + 1):
            sq = i * i
            if can_partition(str(sq), i, 0):
                ans += sq
        return ans


if __name__ == "__main__":
    solution = Solution()
    test_cases = [
        (10, 182),
        (37, 1478),
    ]
    for idx, (n, expected) in enumerate(test_cases):
        result = solution.punishmentNumber(n)
        assert (
            result == expected
        ), f"Case {idx} failed: expected {expected}, got {result}"
    print("All tests passed!")
