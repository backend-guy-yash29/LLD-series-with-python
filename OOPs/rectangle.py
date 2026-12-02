class Rectangle:
    def __init__(self, width, height=None):
        if height is None:
            height = width
        self._width = width
        self._height = height

    def __repr__(self):
        return f"Rectangle(width={self._width}, height={self._height})"

    def _key(self):
        return (self._width, self._height)

    def __eq__(self, other):
        if not isinstance(other, Rectangle):
            return NotImplemented
        return self._key() == other._key()

    def __hash__(self):
        return hash(self._key())

    def area(self):
        return self._width * self._height

    def perimeter(self):
        return 2 * (self._width + self._height)

    def is_square(self):
        return self._width == self._height

    def scaled(self, factor):
        if not isinstance(factor, (int, float)):
            raise TypeError(f"factor must be a number, got {factor!r}")
        return type(self)(self._width * factor, self._height * factor)


if __name__ == "__main__":
    a = Rectangle(2, 3)
    b = Rectangle(2, 3)
    c = Rectangle(3, 2)

    print(a is b)
    print(a == b)
    print(a == c)
    print(a == "2x3")
    print(a != b)               # False  (Python derives != from __eq__)

    print(hash(a) == hash(b))
    print(len({a, b, c})) 
    areas = {a: "first"}
    print(areas[b]) 

    print(Rectangle(4) == Rectangle(4, 4)) 
    print(b in [a, c])
    print([a, c].count(b))

    bigger = a.scaled(2)
    print(bigger.area(), a.area())
    print(bigger is a)              # True (a is unchanged)

    class Tile(Rectangle):
        pass

    print(type(Tile(1, 2).scaled(3)).__name__)   # Tile

    try:
        a.scaled("2")
    except TypeError as error:
        print(f"TypeError: {error}")