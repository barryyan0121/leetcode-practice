"""2283. 判断一个数的数字计数是否等于数位的值"""

from collections import Counter


class Solution:
    def digitCount(self, num: str) -> bool:
        cnt = Counter(num)
        return all(cnt[str(i)] == int(ch) for i, ch in enumerate(num))


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ("1210", True),
        ("030", False),
    ]
    for i, (num, expected) in enumerate(test_cases):
        result = sol.digitCount(num)
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
