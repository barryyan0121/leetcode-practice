"""2129. 将标题首字母大写"""


class Solution:
    def capitalizeTitle(self, title: str) -> str:
        return " ".join(
            w.lower() if len(w) <= 2 else w.capitalize() for w in title.split()
        )


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ("capiTalIze tHe titLe", "Capitalize The Title"),
        ("First leTTeR of EACH Word", "First Letter of Each Word"),
        ("i lOve leetcode", "i Love Leetcode"),
    ]
    for i, (title, expected) in enumerate(test_cases):
        result = sol.capitalizeTitle(title)
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
