"""1678. 设计 Goal 解析器"""


class Solution:
    def interpret(self, command: str) -> str:
        return command.replace("()", "o").replace("(al)", "al")


if __name__ == "__main__":
    test_cases = [
        ("G()(al)", "Goal"),
        ("G()()()()(al)", "Gooooal"),
        ("(al)G(al)()()G", "alGalooG"),
    ]
    for _, (cmd, expected) in enumerate(test_cases):
        assert Solution().interpret(cmd) == expected
