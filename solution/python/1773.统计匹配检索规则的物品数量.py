"""1773. 统计匹配检索规则的物品数量"""


class Solution:
    def countMatches(self, items: list[list[str]], ruleKey: str, ruleValue: str) -> int:
        idx = {"type": 0, "color": 1, "name": 2}[ruleKey]
        return sum(1 for item in items if item[idx] == ruleValue)


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        (
            [
                ["phone", "blue", "pixel"],
                ["computer", "silver", "lenovo"],
                ["phone", "gold", "iphone"],
            ],
            "color",
            "silver",
            1,
        ),
        (
            [
                ["phone", "blue", "pixel"],
                ["computer", "silver", "phone"],
                ["phone", "gold", "iphone"],
            ],
            "type",
            "phone",
            2,
        ),
    ]
    for i, (items, rule_key, rule_value, expected) in enumerate(test_cases):
        result = sol.countMatches(items, rule_key, rule_value)
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
