"""2678. 老人的数目"""


class Solution:
    def countSeniors(self, details: list[str]) -> int:
        return sum(1 for d in details if int(d[11:13]) > 60)


if __name__ == "__main__":
    solution = Solution()
    test_cases = [
        (["7868190130M7522", "5303914400F9211", "9273338290F4010"], 2),
        (["1313579440F2036", "2921522980M5644"], 0),
    ]
    for idx, (details, expected) in enumerate(test_cases):
        result = solution.countSeniors(details)
        assert (
            result == expected
        ), f"Case {idx} failed: expected {expected}, got {result}"
    print("All tests passed!")
