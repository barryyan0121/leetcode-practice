"""1604. 警告一小时内使用相同员工卡大于等于三次的人"""

from collections import defaultdict


class Solution:
    def alertNames(self, keyName: list[str], keyTime: list[str]) -> list[str]:
        records: dict[str, list[int]] = defaultdict(list)
        for name, t in zip(keyName, keyTime):
            h, m = int(t[:2]), int(t[3:])
            records[name].append(h * 60 + m)

        alerted: list[str] = []
        for name, times in records.items():
            times.sort()
            for i in range(2, len(times)):
                if times[i] - times[i - 2] <= 60:
                    alerted.append(name)
                    break

        return sorted(alerted)


if __name__ == "__main__":
    test_cases = [
        (
            (
                ["daniel", "daniel", "daniel", "luis", "luis", "luis", "luis"],
                ["10:00", "10:40", "11:00", "09:00", "11:00", "13:00", "15:00"],
            ),
            ["daniel"],
        ),
        (
            (
                ["alice", "alice", "alice", "bob", "bob", "bob", "bob"],
                ["12:01", "12:00", "18:00", "21:00", "21:20", "21:30", "23:00"],
            ),
            ["bob"],
        ),
    ]
    for _, (args, expected) in enumerate(test_cases):
        assert Solution().alertNames(*args) == expected
