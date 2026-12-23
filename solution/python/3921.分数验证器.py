"""3921. 分数验证器"""


class Solution:
    def scoreValidator(self, events: list[str]) -> list[int]:
        score = 0
        counter = 0
        for event in events:
            if event == "W":
                counter += 1
                if counter == 10:
                    break
            elif event == "WD" or event == "NB":
                score += 1
            else:
                score += int(event)
        return [score, counter]


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        (["1", "4", "W", "6", "WD"], [12, 1]),
        (["WD", "NB", "0", "4", "4"], [10, 0]),
        (["W"] * 11, [0, 10]),
    ]
    for idx, (events, expected) in enumerate(test_cases):
        result = sol.scoreValidator(events)
        assert (
            result == expected
        ), f"Case {idx} failed: got {result}, expected {expected}"
    print("All test cases passed!")
