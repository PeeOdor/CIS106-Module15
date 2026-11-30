# Module 14 - Problem 3
# Piotr Olechno
# Student class using a dictionary for district code / tuition rate pairs


class Student:
    """Represents a student and their enrollment information."""

    # District code : tuition rate per credit hour
    TUITION_RATES = {
        "I": 250.00,   # In district
        "O": 500.00,   # Out of district
        "X": 800.00,   # International
        "G": 250.00,   # Reciprocity (same as in district)
    }

    DISTRICT_NAMES = {
        "I": "In District",
        "O": "Out of District",
        "X": "International",
        "G": "Reciprocity",
    }

    def __init__(self, first_name, last_name, district_code, credits):
        self.first_name = first_name
        self.last_name = last_name
        self.district_code = district_code.upper()
        self.credits = credits

    def compute_tuition(self):
        """Look up the rate in the dictionary; unknown codes use the out-of-district rate."""
        rate = Student.TUITION_RATES.get(self.district_code, Student.TUITION_RATES["O"])
        return self.credits * rate

    def display(self):
        district = Student.DISTRICT_NAMES.get(self.district_code, "Out of District")
        rate = Student.TUITION_RATES.get(self.district_code, Student.TUITION_RATES["O"])
        print(f"Student:       {self.first_name} {self.last_name}")
        print(f"District code: {self.district_code} ({district})")
        print(f"Credits:       {self.credits} @ ${rate:,.2f}/credit")
        print(f"Tuition owed:  ${self.compute_tuition():,.2f}")
        print()


# Instantiate at least one student of each district code
students = [
    Student("Maria", "Lopez", "I", 12),
    Student("James", "Carter", "O", 9),
    Student("Aiko", "Tanaka", "X", 15),
    Student("Derek", "Hill", "G", 6),
]

for s in students:
    s.display()