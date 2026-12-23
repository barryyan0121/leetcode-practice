"""2517. 礼盒的最大甜蜜度"""


class Solution:
    def maximumTastiness(self, price: list[int], k: int) -> int:
        price.sort()

        def can_pick(gap: int) -> bool:
            count = 1
            last = price[0]
            for p in price[1:]:
                if p - last >= gap:
                    count += 1
                    last = p
                    if count == k:
                        return True
            return False

        lo, hi = 0, (price[-1] - price[0]) // (k - 1)
        while lo < hi:
            mid = (lo + hi + 1) // 2
            if can_pick(mid):
                lo = mid
            else:
                hi = mid - 1
        return lo


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([13, 5, 1, 8, 21, 2], 3, 8),
        ([1, 3, 1], 2, 2),
        ([7, 7, 7, 7], 2, 0),
    ]
    for i, (price, k, expected) in enumerate(test_cases):
        result = sol.maximumTastiness(price[:], k)
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
