"""1276. 不浪费原料的汉堡制作方案"""


class Solution:
    def numOfBurgers(self, tomatoSlices: int, cheeseSlices: int) -> list[int]:
        diff = tomatoSlices - 2 * cheeseSlices
        if diff < 0 or diff % 2 != 0:
            return []
        jumbo = diff // 2
        small = cheeseSlices - jumbo
        if small < 0:
            return []
        return [jumbo, small]


if __name__ == "__main__":
    test_cases = [
        ((16, 7), [1, 6]),
        ((17, 4), []),
        ((4, 17), []),
        ((0, 0), [0, 0]),
    ]
    for _, (args, expected) in enumerate(test_cases):
        assert Solution().numOfBurgers(*args) == expected
