"""2512. 奖励最顶尖的 K 名学生"""


class Solution:
    def topStudents(
        self,
        positive_feedback: list[str],
        negative_feedback: list[str],
        report: list[str],
        student_id: list[int],
        k: int,
    ) -> list[int]:
        pos = set(positive_feedback)
        neg = set(negative_feedback)
        scored: list[tuple[int, int]] = []
        for rep, sid in zip(report, student_id):
            score = 0
            for word in rep.split():
                if word in pos:
                    score += 3
                elif word in neg:
                    score -= 1
            scored.append((-score, sid))
        scored.sort()
        return [sid for _, sid in scored[:k]]


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        (
            ["smart", "brilliant", "studious"],
            ["not"],
            ["this student is studious", "the student is smart"],
            [1, 2],
            2,
            [1, 2],
        ),
        (
            ["smart", "brilliant", "studious"],
            ["not"],
            ["this student is not studious", "the student is smart"],
            [1, 2],
            2,
            [2, 1],
        ),
    ]
    for i, (pf, nf, rep, sid, k, expected) in enumerate(test_cases):
        result = sol.topStudents(pf, nf, rep, sid, k)
        assert (
            result == expected
        ), f"Test case {i} failed: expected {expected}, got {result}"
    print("All test cases passed!")
