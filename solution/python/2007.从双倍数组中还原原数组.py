"""2007. 从双倍数组中还原原数组"""

from collections import Counter


class Solution:
    def findOriginalArray(self, changed: list[int]) -> list[int]:
        if len(changed) % 2 != 0:
            return []
        cnt = Counter(changed)
        ans: list[int] = []
        for x in sorted(cnt):
            if cnt[x] == 0:
                continue
            if x == 0:
                if cnt[0] % 2 != 0:
                    return []
                ans.extend([0] * (cnt[0] // 2))
                cnt[0] = 0
            else:
                if cnt[2 * x] < cnt[x]:
                    return []
                ans.extend([x] * cnt[x])
                cnt[2 * x] -= cnt[x]
                cnt[x] = 0
        return ans


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([1, 3, 4, 2, 6, 8], [1, 3, 4]),
        ([6, 3, 0, 1], []),
        ([1], []),
    ]
    for i, (changed, expected) in enumerate(test_cases):
        result = sol.findOriginalArray(changed)
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
