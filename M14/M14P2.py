# Module 14 - Problem 2
# Piotr Olechno
# Student class that computes tuition owed


class Student:
    """Represents a student and their enrollment information."""

    IN_DISTRICT_RATE = 250.00
    OUT_DISTRICT_RATE = 500.00

    def __init__(self, first_name, last_name, district_code, credits):
        self.first_name = first_name
        self.last_name = last_name
        self.district_code = district_code.upper()
        self.credits = credits

    def compute_tuition(self):
        """In district (I) = $250/credit, anything else = $500/credit."""
        if self.district_code == "I":
            return self.credits * Student.IN_DISTRICT_RATE
        else:
            return self.credits * Student.OUT_DISTRICT_RATE

    def display(self):
        print(f"Student:       {self.first_name} {self.last_name}")
        print(f"District code: {self.district_code}")
        print(f"Credits:       {self.credits}")
        print(f"Tuition owed:  ${self.compute_tuition():,.2f}")
        print()


# Test the class
student_1 = Student("Maria", "Lopez", "I", 12)
student_2 = Student("James", "Carter", "O", 9)

student_1.display()
student_2.display()