#define the object
class Employee:
    def __init__(self, first, last, pay):
        self.first = first
        self.last = last
        self.pay = pay
        self.email = first + '.' + last + '@company.com'

    def bonus(self, rate):
        b = float(rate) * float(self.pay)
        return b

# instantiate the object
empl1 = Employee('Frank', 'Alvino', 60000.00)

#use the object
print(empl1.email)
print(empl1.first)
print(empl1.last)
print(empl1.pay)
print(empl1.bonus(0.10))
print(empl1.bonus(0.20))

# enter a bonus rate and display the bonus
rate = float(input("Enter a bonus rate (e.g. 0.10 for 10%): "))
print(f"Bonus for {empl1.first} {empl1.last}: ${empl1.bonus(rate):,.2f}")