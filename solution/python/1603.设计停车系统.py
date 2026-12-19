"""1603. 设计停车系统"""


class ParkingSystem:
    def __init__(self, big: int, medium: int, small: int):
        self.slots = [0, big, medium, small]

    def addCar(self, carType: int) -> bool:
        if self.slots[carType] > 0:
            self.slots[carType] -= 1
            return True
        return False


if __name__ == "__main__":
    ps = ParkingSystem(1, 1, 0)
    test_cases = [
        (1, True),
        (2, True),
        (3, False),
        (1, False),
    ]
    for _, (car_type, expected) in enumerate(test_cases):
        assert ps.addCar(car_type) == expected
