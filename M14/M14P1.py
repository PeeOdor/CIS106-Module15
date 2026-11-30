# Module 14 - Problem 1
# Piotr Olechno
# Simple Employee class with a bonus method


class Employee:
    """Represents an employee with a first name, last name, and salary."""

    def __init__(self, first, last, salary):
        self.first = first
        self.last = last
        self.salary = salary
        self.email = first.lower() + "." + last.lower() + "@company.com"

    def fullname(self):
        return f"{self.first} {self.last}"

    def compute_bonus(self, bonus_rate):
        """Return the bonus: bonus rate x salary."""
        return bonus_rate * self.salary


# Test the class
emp_1 = Employee("Corey", "Smith", 50000)
emp_2 = Employee("Test", "User", 60000)

print("Employee 1:", emp_1.fullname(), "|", emp_1.email, "| Salary: $" + format(emp_1.salary, ",.2f"))
print("Employee 2:", emp_2.fullname(), "|", emp_2.email, "| Salary: $" + format(emp_2.salary, ",.2f"))
print()

# Demonstrate the bonus method
rate = float(input(f"Enter a bonus rate for {emp_1.fullname()} (e.g. 0.10 for 10%): "))
bonus = emp_1.compute_bonus(rate)
print(f"{emp_1.fullname()}'s bonus at a rate of {rate:.2%} is ${bonus:,.2f}")