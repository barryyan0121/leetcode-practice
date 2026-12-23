"""3767. 选择K个任务的最大总分数"""


class Solution:
    def maxPoints(
        self, technique1: list[int], technique2: list[int], k: int
    ) -> int:
        base = sum(technique2)
        diffs = sorted(
            (a - b for a, b in zip(technique1, technique2)), reverse=True
        )
        total = base + sum(diffs[:k])
        for d in diffs[k:]:
            if d > 0:
                total += d
            else:
                break
        return total


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([5, 2, 10], [10, 3, 8], 2, 22),
        ([10, 20, 30], [5, 15, 25], 2, 60),
        ([1, 2, 3], [4, 5, 6], 0, 15),
    ]
    for idx, (t1, t2, k, expected) in enumerate(test_cases):
        result = sol.maxPoints(t1, t2, k)
        assert result == expected, f"Case {idx} failed: got {result}, expected {expected}"
    print("All test cases passed!")
