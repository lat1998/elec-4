# Full name: Marvin [ADD YOUR FULL NAME]
# IV-BSIT C | P7 | 2026-11-22
class Student:
    def __init__(self, name, year, score):
        self.name = name
        self.year = year
        self.change_score(score)
    def score(self):
        return self.__score
    def change_score(self, number):
        valid = type(number) in (int, float) and 0 <= number <= 100
        if not valid:
            raise ValueError("Use a numeric score between 0 and 100.")
        self.__score = number
    def update(self, name, score):
        self.change_score(score)
        self.name = name
    def display(self):
        return f"Name: {self.name} | Year: {self.year} | Score: {self.score()}"

class Course:
    def __init__(self, code, title):
        self.code, self.title = code, title

class Enrollment:
    def __init__(self, course):
        self.course = course
        self.entries = []
    def register(self, student):
        self.entries.append(student)
    def report(self):
        print(self.course.code, self.course.title)
        print("\n".join(student.display() for student in self.entries))

def main():
    print("Manuelito Latiza | P7 | IV-BSIT C - Enrollment")
    enrollment = Enrollment(Course("ELEC 4", "Python Programming"))
    jack = Student("Jack", 4, 77)
    kate = Student("Kate", 4, 89)
    leo = Student("Leo", 4, 93)
    enrollment.register(jack)
    enrollment.register(kate)
    enrollment.register(leo)
    print("Before:", jack.display())
    jack.update("Jack Lopez", 85)
    print("After:", jack.display())
    try: jack.change_score("bad")
    except ValueError as error: print("Rejected:", error)
    enrollment.report()

if __name__ == "__main__":
    main()
