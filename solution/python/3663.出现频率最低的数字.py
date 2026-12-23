"""3663. 出现频率最低的数字"""

from collections import Counter


class Solution:
    def getLeastFrequentDigit(self, n: int) -> int:
        cnt = Counter(str(n))
        return int(min(cnt, key=lambda d: (cnt[d], int(d))))


if __name__ == "__main__":
    solution = Solution()
    test_cases = [
        (1553322, 1),
        (723344511, 2),
    ]
    for idx, (n, expected) in enumerate(test_cases):
        result = solution.getLeastFrequentDigit(n)
        assert (
            result == expected
        ), f"Case {idx} failed: expected {expected}, got {result}"
    print("All tests passed!")
