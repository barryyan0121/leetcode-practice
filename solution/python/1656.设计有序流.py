"""1656. 设计有序流"""


class OrderedStream:
    def __init__(self, n: int):
        self.stream: list[str] = [""] * (n + 1)
        self.ptr = 1

    def insert(self, idKey: int, value: str) -> list[str]:
        self.stream[idKey] = value
        res: list[str] = []
        while self.ptr < len(self.stream) and self.stream[self.ptr]:
            res.append(self.stream[self.ptr])
            self.ptr += 1
        return res


if __name__ == "__main__":
    os_obj = OrderedStream(5)
    test_cases = [
        ((3, "ccccc"), []),
        ((1, "aaaaa"), ["aaaaa"]),
        ((2, "bbbbb"), ["bbbbb", "ccccc"]),
        ((5, "eeeee"), []),
        ((4, "ddddd"), ["ddddd", "eeeee"]),
    ]
    for _, (args, expected) in enumerate(test_cases):
        assert os_obj.insert(*args) == expected
