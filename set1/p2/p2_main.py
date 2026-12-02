# Full name: Marvin [ADD YOUR FULL NAME]
# IV-BSIT C | P2 | 2026-11-22
import student_utils
from student_utils import maximum_grade, minimum_grade
from datetime import datetime

def input_values():
    values = []
    more = "y"
    while more == "y":
        try:
            value = float(input("Enter a grade: "))
            if value < 0 or value > 100 or value != value:
                raise ValueError
        except ValueError:
            print("Invalid grade: use a number from 0 through 100.")
            continue
        values.append(value)
        more = input("Add another? y/n: ").strip().lower()
        while more not in ("y", "n"):
            more = input("Please choose y or n: ").strip().lower()
    return values

def main():
    print("Manuelito Latiza | IV-BSIT C | P2 - Module report")
    values = input_values()
    print("Report time:", datetime.now().isoformat(timespec="seconds"))
    print("Average:", round(student_utils.compute_average(values), 2))
    print("Highest:", maximum_grade(values))
    print("Lowest:", minimum_grade(values))
    print("Status:", student_utils.check_result(values))

if __name__ == "__main__":
    main()
