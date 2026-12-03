from abc import ABC, abstractmethod
import math


class Shape(ABC):
    def __init__(self, size):
        if size <= 0:
            raise ValueError("Kich thuoc phai lon hon 0")
        self._size = size

    @property
    def size(self):
        return self._size

    @abstractmethod
    def area(self):
        pass


class Square(Shape):
    def __init__(self, side):
        super().__init__(side)

    def area(self):
        return self.size * self.size


class Circle(Shape):
    def __init__(self, radius):
        super().__init__(radius)

    def area(self):
        return math.pi * (self.size ** 2)


def total_area(shapes):
    total = 0
    for shape in shapes:
        total += shape.area()
    return total


if __name__ == "__main__":
    sq = Square(3)
    ci = Circle(2)

    print(sq.size)
    print(f"{sq.area():.2f}")
    print(f"{ci.area():.2f}")
    print(f"{total_area([sq, ci]):.2f}")
    print(total_area([]))

    for invalid in (lambda: Shape(3), lambda: Circle(0), lambda: Square(-1)):
        try:
            invalid()
        except (TypeError, ValueError) as e:
            print(type(e).__name__, ":", e)