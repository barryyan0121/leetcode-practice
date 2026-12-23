"""2337. 移动片段得到字符串"""


class Solution:
    def canChange(self, start: str, target: str) -> bool:
        n = len(start)
        i = j = 0
        while i < n or j < n:
            while i < n and start[i] == "_":
                i += 1
            while j < n and target[j] == "_":
                j += 1
            if i == n or j == n:
                return i == n and j == n
            if start[i] != target[j]:
                return False
            if start[i] == "L" and i < j:
                return False
            if start[i] == "R" and i > j:
                return False
            i += 1
            j += 1
        return True


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ("_L__R__R_", "L______RR", True),
        ("R_L_", "__LR", False),
        ("_R", "R_", False),
    ]
    for i, (start, target, expected) in enumerate(test_cases):
        result = sol.canChange(start, target)
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
