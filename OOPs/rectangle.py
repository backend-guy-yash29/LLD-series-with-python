class Rectangle:
    def __init__(self, width, height=None):
        if height is None:
            height = width
        self._width = width
        self._height = height

    def __repr__(self):
        return f"Rectangle(width={self._width}, height={self._height})"

    def area(self):
        return self._width * self._height

    def perimeter(self):
        return 2 * (self._width + self._height)

    def is_square(self):
        return self._width == self._height


if __name__ == "__main__":
    r = Rectangle(2, 3)
    print(r)                  # Rectangle(width=2, height=3)
    print(r.area())           # 6
    print(r.perimeter())      # 10
    print(r.is_square())      # False

    s = Rectangle(4)
    print(s)                  # Rectangle(width=4, height=4)
    print(s.is_square())      # True