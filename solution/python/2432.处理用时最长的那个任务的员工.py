"""2432. 处理用时最长的那个任务的员工"""


class Solution:
    def hardestWorker(self, n: int, logs: list[list[int]]) -> int:
        prev = 0
        best_dur = -1
        best_id = n
        for emp_id, leave in logs:
            dur = leave - prev
            prev = leave
            if dur > best_dur or (dur == best_dur and emp_id < best_id):
                best_dur = dur
                best_id = emp_id
        return best_id


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        (10, [[0, 3], [2, 5], [0, 9], [1, 15]], 1),
        (26, [[1, 1], [3, 7], [2, 12], [7, 17]], 3),
        (2, [[0, 10], [1, 20]], 0),
    ]
    for i, (n, logs, expected) in enumerate(test_cases):
        result = sol.hardestWorker(n, logs)
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
