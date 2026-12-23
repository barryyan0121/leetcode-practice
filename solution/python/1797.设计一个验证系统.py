"""1797. 设计一个验证系统"""


class AuthenticationManager:
    def __init__(self, timeToLive: int):
        self.ttl = timeToLive
        self.tokens: dict[str, int] = {}

    def generate(self, tokenId: str, currentTime: int) -> None:
        self.tokens[tokenId] = currentTime + self.ttl

    def renew(self, tokenId: str, currentTime: int) -> None:
        if tokenId in self.tokens and self.tokens[tokenId] > currentTime:
            self.tokens[tokenId] = currentTime + self.ttl

    def countUnexpiredTokens(self, currentTime: int) -> int:
        return sum(1 for exp in self.tokens.values() if exp > currentTime)


if __name__ == "__main__":
    test_cases = [
        (
            5,
            [
                ("renew", ["aaa", 1], None),
                ("generate", ["aaa", 2], None),
                ("countUnexpiredTokens", [6], 1),
                ("generate", ["bbb", 7], None),
                ("renew", ["aaa", 8], None),
                ("renew", ["bbb", 10], None),
                ("countUnexpiredTokens", [15], 0),
            ],
        )
    ]
    for i, (ttl, ops) in enumerate(test_cases):
        mgr = AuthenticationManager(ttl)
        for op, args, expected in ops:
            result = getattr(mgr, op)(*args)
            assert (
                result == expected
            ), f"Test case {i} op {op} failed: expected {expected}, got {result}"
    print("All test cases passed!")
