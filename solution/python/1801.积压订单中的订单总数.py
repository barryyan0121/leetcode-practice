"""1801. 积压订单中的订单总数"""

import heapq


class Solution:
    def getNumberOfBacklogOrders(self, orders: list[list[int]]) -> int:
        mod = 10**9 + 7
        buy_heap: list[tuple[int, int]] = []  # (-price, amount)
        sell_heap: list[tuple[int, int]] = []  # (price, amount)

        for price, amount, order_type in orders:
            if order_type == 0:
                while amount > 0 and sell_heap and sell_heap[0][0] <= price:
                    s_price, s_amt = heapq.heappop(sell_heap)
                    matched = min(amount, s_amt)
                    amount -= matched
                    s_amt -= matched
                    if s_amt > 0:
                        heapq.heappush(sell_heap, (s_price, s_amt))
                if amount > 0:
                    heapq.heappush(buy_heap, (-price, amount))
            else:
                while amount > 0 and buy_heap and -buy_heap[0][0] >= price:
                    neg_b_price, b_amt = heapq.heappop(buy_heap)
                    matched = min(amount, b_amt)
                    amount -= matched
                    b_amt -= matched
                    if b_amt > 0:
                        heapq.heappush(buy_heap, (neg_b_price, b_amt))
                if amount > 0:
                    heapq.heappush(sell_heap, (price, amount))

        return (sum(a for _, a in buy_heap) + sum(a for _, a in sell_heap)) % mod


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([[10, 5, 0], [15, 2, 1], [25, 1, 1], [30, 4, 0]], 6),
        ([[7, 1000000000, 1], [15, 3, 0], [5, 999999995, 0], [5, 1, 1]], 999999984),
    ]
    for i, (orders, expected) in enumerate(test_cases):
        result = sol.getNumberOfBacklogOrders(orders)
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
