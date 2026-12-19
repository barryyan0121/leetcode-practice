"""1491. 去掉最低工资和最高工资后的工资平均值"""


class Solution:
    def average(self, salary: list[int]) -> float:
        return (sum(salary) - min(salary) - max(salary)) / (len(salary) - 2)


if __name__ == "__main__":
    test_cases = [
        ([4000, 3000, 1000, 2000], 2500.0),
        ([1000, 2000, 3000], 2000.0),
    ]
    for _, (salary, expected) in enumerate(test_cases):
        assert abs(Solution().average(salary) - expected) < 1e-5
