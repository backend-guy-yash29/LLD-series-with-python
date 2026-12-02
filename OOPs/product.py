class Product:
    count = 0

    def __init__(self, name, price, qty=1):
        if not self.is_valid_price(price):
            raise ValueError(f"price must be a positive integer, got {price!r}")
        if not (isinstance(qty, int) and qty >= 0):             # assumption: 0 stock allowed
            raise ValueError(f"qty must be a non-negative integer, got {qty!r}")
        self._name = name
        self._price = price
        self._qty = qty
        Product.count += 1

    def __repr__(self):
        return f"Product(name={self._name!r}, price={self._price}, qty={self._qty})"

    def total_value(self):
        return self._price * self._qty

    @classmethod
    def from_string(cls, text):
        name, price, qty = (part.strip() for part in text.split(","))
        return cls(name, int(price), int(qty))

    @classmethod
    def total_created(cls):
        return cls.count

    @staticmethod
    def is_valid_price(value):
        return isinstance(value, int) and not isinstance(value, bool) and value > 0


if __name__ == "__main__":
    pen = Product("pen", 10, 5)
    print(pen)  # Product(name='pen', price=10, qty=5)
    print(pen.total_value()) # 50

    book = Product.from_string("book, 250, 2")
    print(book)  # Product(name='book', price=250, qty=2)
    print(Product.total_created())   # 2
    print(Product.is_valid_price(-5)) # False

    invalid_arguments = (("ink", -5), ("ink", 10, -1), ("ink", True))
    for arguments in invalid_arguments:
        try:
            Product(*arguments)
        except ValueError as error:
            print(f"ValueError: {error}")
    # ValueError: price must be a positive integer, got -5
    # ValueError: qty must be a non-negative integer, got -1
    # ValueError: price must be a positive integer, got True

    print(Product.total_created())          # 2  (failed creations are not counted)