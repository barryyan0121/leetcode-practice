"""1774. 最接近目标价格的甜点成本"""


class Solution:
    def closestCost(
        self, baseCosts: list[int], toppingCosts: list[int], target: int
    ) -> int:
        ans = baseCosts[0]

        def dfs(idx: int, cur: int) -> None:
            nonlocal ans
            if abs(cur - target) < abs(ans - target) or (
                abs(cur - target) == abs(ans - target) and cur < ans
            ):
                ans = cur
            if idx == len(toppingCosts) or cur >= target:
                return
            t = toppingCosts[idx]
            dfs(idx + 1, cur)
            dfs(idx + 1, cur + t)
            dfs(idx + 1, cur + 2 * t)

        for base in baseCosts:
            dfs(0, base)
        return ans


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([1, 7], [3, 4], 10, 10),
        ([2, 3], [4, 5, 100], 18, 17),
        ([3, 10], [2, 5], 9, 8),
    ]
    for i, (base_costs, topping_costs, target, expected) in enumerate(test_cases):
        result = sol.closestCost(base_costs, topping_costs, target)
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
