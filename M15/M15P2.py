# Module 15 - Problem 2
# Piotr Olechno
# Car class and a derived Sportcar class with option methods


class Car:
    """Base class for a car."""

    DISCOUNT_RATE = 0.90

    def __init__(self, make, model, sticker_price):
        self._make = make
        self._model = model
        self._sticker_price = sticker_price

    def make(self):
        return self._make

    def model(self):
        return self._model

    def sticker_price(self):
        return self._sticker_price

    def discount_price(self):
        """Discount price is 90% of the sticker price."""
        return self._sticker_price * Car.DISCOUNT_RATE

    def display(self):
        print(f"Car:            {self.make()} {self.model()}")
        print(f"Sticker price:  ${self.sticker_price():,.2f}")
        print(f"Discount price: ${self.discount_price():,.2f}")


class Sportcar(Car):
    """Derived class - a Car with sport options that add to the price."""

    SPORT_WHEELS_PRICE = 1000.00
    SPORT_ENGINE_PRICE = 3000.00
    SPORT_INTERIOR_PRICE = 2000.00

    def __init__(self, make, model, sticker_price,
                 wheels='N', engine='N', interior='N'):
        super().__init__(make, model, sticker_price)
        self.set_options(wheels, engine, interior)

    def set_options(self, wheels, engine, interior):
        """Set each option to Y (include) or N (don't include)."""
        self.wheels = wheels.upper()
        self.engine = engine.upper()
        self.interior = interior.upper()
    def sport_wheels(self):
        return Sportcar.SPORT_WHEELS_PRICE if self.wheels == 'Y' else 0.00

    def sport_engine(self):
        return Sportcar.SPORT_ENGINE_PRICE if self.engine == 'Y' else 0.00

    def sport_interior(self):
        return Sportcar.SPORT_INTERIOR_PRICE if self.interior == 'Y' else 0.00

    def updated_price(self):
        """Discount price plus every option that is set to Y."""
        return (self.discount_price() + self.sport_wheels()
                + self.sport_engine() + self.sport_interior())

    def display(self):
        super().display()
        print(f"  SportWheels   ({self.wheels}): ${self.sport_wheels():,.2f}")
        print(f"  SportEngine   ({self.engine}): ${self.sport_engine():,.2f}")
        print(f"  SportInterior ({self.interior}): ${self.sport_interior():,.2f}")
        print(f"Updated price:  ${self.updated_price():,.2f}")


car1 = Car('Toyota', 'Camry', 28000.00)
car2 = Car('Honda', 'Civic', 24000.00)

print("========== Cars ==========")
for c in [car1, car2]:
    c.display()
    print()

sport1 = Sportcar('Ford', 'Mustang', 45000.00)
sport2 = Sportcar('Chevrolet', 'Corvette', 68000.00)

combinations = []
for w in ['N', 'Y']:
    for e in ['N', 'Y']:
        for i in ['N', 'Y']:
            combinations.append((w, e, i))

for s in [sport1, sport2]:
    print(f"========== {s.make()} {s.model()} - all option combinations ==========")
    for number, (w, e, i) in enumerate(combinations, start=1):
        s.set_options(w, e, i)
        print(f"--- Combination {number} ---")
        s.display()
        print()