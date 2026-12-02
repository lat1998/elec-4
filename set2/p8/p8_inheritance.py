# Full name: Marvin [ADD YOUR FULL NAME]
# IV-BSIT C | P8 | 2026-11-22
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    def introduce(self):
        return f"{self.name} ({self.age}) is a campus member."

class Student(Person):
    def __init__(self, name, age, course, year):
        super().__init__(name, age)
        self.course = course
        self.year = year
    def introduce(self):
        return f"{self.name} ({self.age}) studies {self.course}, year {self.year}."

class Teacher(Person):
    def __init__(self, name, age, subjects):
        super().__init__(name, age)
        self.subjects = subjects
    def introduce(self):
        return f"{self.name} ({self.age}) teaches " + ", ".join(self.subjects) + "."

def main():
    print("Manuelito Latiza | IV-BSIT C | P8 - School roles")
    staff = Teacher("June", 44, ["Python", "Node.js"])
    student = Student("Kyle", 22, "BSIT", 4)
    guest = Person("Lia", 31)
    for member in [staff, student, guest]:
        message = member.introduce()
        print(message)

# Student and Teacher are specialized versions of Person.
# They call super to reuse the parent's attribute initialization.
# Their introduce methods override the basic campus-member message.
# One loop accepts all the types and selects each object's behavior, which is polymorphism.

if __name__ == "__main__":
    main()
