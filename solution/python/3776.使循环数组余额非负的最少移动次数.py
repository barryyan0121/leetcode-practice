"""3776. 使循环数组余额非负的最少移动次数"""


class Solution:
    def minMoves(self, balance: list[int]) -> int:
        n = len(balance)
        neg_idx = -1
        total = 0
        for i, val in enumerate(balance):
            total += val
            if val < 0:
                neg_idx = i
        if neg_idx == -1:
            return 0
        if total < 0:
            return -1

        need = -balance[neg_idx]
        moves = 0
        d = 1
        while need > 0:
            left = (neg_idx - d) % n
            right = (neg_idx + d) % n
            avail = balance[left] if left == right else balance[left] + balance[right]
            take = min(need, avail)
            moves += take * d
            need -= take
            d += 1
        return moves


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([5, 1, -4], 4),
        ([1, 2, -5, 2], 6),
        ([-3, 2], -1),
        ([1, 2, 3], 0),
    ]
    for idx, (balance, expected) in enumerate(test_cases):
        result = sol.minMoves(balance)
        assert (
            result == expected
        ), f"Case {idx} failed: got {result}, expected {expected}"
    print("All test cases passed!")
