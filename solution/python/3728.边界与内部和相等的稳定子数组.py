"""3728. 边界与内部和相等的稳定子数组"""

from collections import defaultdict
from itertools import accumulate


class Solution:
    def countStableSubarrays(self, capacity: list[int]) -> int:
        s = list(accumulate(capacity, initial=0))
        n = len(capacity)
        ans = 0
        cnt: dict[tuple[int, int], int] = defaultdict(int)
        for r in range(2, n):
            l = r - 2
            cnt[(capacity[l], capacity[l] + s[l + 1])] += 1
            ans += cnt[(capacity[r], s[r])]
        return ans


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([9, 3, 3, 3, 9], 2),
        ([1, 2, 3, 4, 5], 0),
        ([-4, 4, 0, 0, -8, -4], 1),
    ]
    for i, (capacity, expected) in enumerate(test_cases):
        result = sol.countStableSubarrays(capacity)
        assert result == expected, f"Case {i} failed: expected {expected}, got {result}"
    print(f"All {len(test_cases)} test cases passed!")
