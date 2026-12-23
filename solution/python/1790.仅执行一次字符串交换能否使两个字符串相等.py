"""1790. 仅执行一次字符串交换能否使两个字符串相等"""


class Solution:
    def areAlmostEqual(self, s1: str, s2: str) -> bool:
        diffs = [(a, b) for a, b in zip(s1, s2) if a != b]
        if not diffs:
            return True
        return len(diffs) == 2 and diffs[0] == diffs[1][::-1]


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ("bank", "kanb", True),
        ("attack", "defend", False),
        ("kelb", "kelb", True),
    ]
    for i, (s1, s2, expected) in enumerate(test_cases):
        result = sol.areAlmostEqual(s1, s2)
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
