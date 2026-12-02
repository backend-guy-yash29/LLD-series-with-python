class Temperature:
    
    KELVIN_OFFSET = 273.15
    DECIMALS = 2

    def __init__(self, kelvin):
        if kelvin < 0:
            raise ValueError(f"Temperature in kelvin must not be negative, got {kelvin} K")
        self._kelvin = kelvin

    def __repr__(self):
        return f"Temperature(celsius={self.to_celsius()})"

    @classmethod
    def from_celsius(cls, celsius):
        return cls(celsius + cls.KELVIN_OFFSET)

    @classmethod
    def from_fahrenheit(cls, fahrenheit):
        return cls.from_celsius(cls.fahrenheit_to_celsius(fahrenheit))

    @staticmethod
    def celsius_to_fahrenheit(celsius):
        return Temperature._round(celsius * 9 / 5 + 32)

    @staticmethod
    def fahrenheit_to_celsius(fahrenheit):
        return Temperature._round((fahrenheit - 32) * 5 / 9)

    @staticmethod
    def _round(value):
        return round(value, Temperature.DECIMALS)

    def to_kelvin(self):
        return self._round(self._kelvin)

    def to_celsius(self):
        return self._round(self._kelvin - self.KELVIN_OFFSET)

    def to_fahrenheit(self):
        return self.celsius_to_fahrenheit(self._kelvin - self.KELVIN_OFFSET)


if __name__ == "__main__":
    t = Temperature.from_celsius(25)
    print(t)                                                # Temperature(celsius=25.0)
    print(t.to_fahrenheit())                                # 77.0
    print(t.to_kelvin())                                    # 298.15

    print(Temperature.from_fahrenheit(212).to_celsius())    # 100.0
    print(Temperature.from_fahrenheit(98.6))                # Temperature(celsius=37.0)

    print(Temperature(0).to_celsius())                      # -273.15
    print(Temperature.from_celsius(-273.15))                # Temperature(celsius=-273.15)

    print(Temperature.celsius_to_fahrenheit(100))           # 212.0
    print(Temperature.fahrenheit_to_celsius(32))            # 0.0

    invalid_creations = (
        lambda: Temperature.from_celsius(-300),
        lambda: Temperature(-1),
        lambda: Temperature.from_fahrenheit(-500),
    )
    for create in invalid_creations:
        try:
            create()
        except ValueError as error:
            print(f"ValueError: {error}")

    class Lab(Temperature):
        pass

    print(type(Lab.from_celsius(20)).__name__)              # Lab