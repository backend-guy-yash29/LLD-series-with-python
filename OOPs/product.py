from functools import total_ordering

@total_ordering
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

    def __eq__(self,other):
        if not isinstance(other,Product):
            return NotImplemented

        return (other._price,other._name) == self._key()

    def _key(self):
        return self._price,self._name

    def __lt__(self, other):
        if not isinstance(other,Product):
            return NotImplemented

        return (other._price,other._name) > self._key()

    def __hash__(self):
        return hash (self._key())

    def merge(self,other):
        if (self != other):
            raise ValueError(f"Object passed must have same name and price, recieved object {other} with current object {self}")
        self._qty += other._qty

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
    pen_again = Product("pen", 10, 7)       # same name and price, different stock
    eraser = Product("eraser", 10, 3)       # same price, different name
    book = Product("book", 250, 2)

    print(pen == pen_again)                 # True   (stock is ignored)
    print(pen == eraser)                    # False
    print(eraser < pen)                     # True   (same price, "eraser" < "pen")
    print(pen < book)                       # True
    print(book > pen)                       # True
    print(pen <= pen_again)                 # True
    print(pen >= eraser)                    # True
    print(len({pen, pen_again, eraser}))    # 2
    print(min(pen, book, eraser))           # Product(name='eraser', price=10, qty=3)
    pen.merge(pen_again)
    print(pen)
    print(pen_again)
    pen.merge(eraser)
    pen < 5 