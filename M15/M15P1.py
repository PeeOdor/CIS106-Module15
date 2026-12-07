# Module 15 - Problem 1
# Piotr Olechno
# Manager class derived from the Employee class (Module 14)


class Employee:
    """Base class - the Employee class from Module 14."""

    def __init__(self, first, last, pay):
        self.first = first
        self.last = last
        self.pay = pay
        self.email = first + '.' + last + '@company.com'

    def bonus(self, rate):
        b = float(rate) * float(self.pay)
        return b

    def display(self):
        print(f"Name:   {self.first} {self.last}")
        print(f"Email:  {self.email}")
        print(f"Salary: ${self.pay:,.2f}")


class Manager(Employee):
    """Derived class - a Manager is an Employee with a long term bonus."""

    LONG_TERM_BONUS_RATE = 0.40

    def __init__(self, first, last, pay):
        super().__init__(first, last, pay)

    def long_term_bonus(self):
        """Long term bonus is 40% of the manager's salary."""
        return float(self.pay) * Manager.LONG_TERM_BONUS_RATE

    def display(self):
        super().display()
        print(f"Long term bonus (40%): ${self.long_term_bonus():,.2f}")


empl1 = Employee('Frank', 'Alvino', 60000.00)
empl2 = Employee('Lisa', 'Nguyen', 52000.00)
mgr1 = Manager('Karen', 'Brooks', 95000.00)
mgr2 = Manager('David', 'Ramirez', 110000.00)

print("----- Employees -----")
for e in [empl1, empl2]:
    e.display()
    print(f"10% bonus: ${e.bonus(0.10):,.2f}")
    print()

print("----- Managers -----")
for m in [mgr1, mgr2]:
    m.display()
    print(f"10% bonus (inherited): ${m.bonus(0.10):,.2f}")
    print()