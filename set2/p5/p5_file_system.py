# Full name: Marvin [ADD YOUR FULL NAME]
# IV-BSIT C | P5 | 2026-11-22
import json
from pathlib import Path
FILE = Path(__file__).with_name("students.txt")

def load():
    students = []
    try:
        with open(FILE, encoding="utf-8") as stream:
            for line in stream:
                students.append(json.loads(line))
    except FileNotFoundError:
        print("No file found; loaded zero students.")
    return students

def save(students):
    with open(FILE, "w", encoding="utf-8") as stream:
        for row in students:
            stream.write(json.dumps(row) + "\n")

def text(prompt):
    value = input(prompt).strip()
    while not value:
        print("This field cannot be empty.")
        value = input(prompt).strip()
    return value

def grade():
    while True:
        try:
            value = float(input("General average (0-100): "))
            if 0 <= value <= 100:
                return value
            raise ValueError
        except ValueError:
            print("Invalid average. Enter a number from 0 to 100.")

def find_index(students, key):
    found = -1
    for i, row in enumerate(students):
        if row[0].lower() == key.lower():
            found = i
            break
    return found

def read_student(key):
    name = text("Name of student: ")
    section = text("Course and section: ")
    average = grade()
    return [key, name, section, average]

def print_student(row):
    print("Student ID:", row[0], "| Name:", row[1], "| Class:", row[2], "| Average:", row[3])

def main():
    print("Manuelito Latiza | IV-BSIT C | P5 - Saved student cards")
    try:
        students = load()
    except (OSError, ValueError) as error:
        print("Cannot read data:", error)
        return
    option = ""
    while option != "0":
        option = input("1 New | 2 All | 3 Find | 4 Change | 0 End: ")
        try:
            if option == "2":
                for row in students: print_student(row)
                print("Total:", len(students))
            elif option in ("1", "3", "4"):
                key = text("Student ID: ")
                index = find_index(students, key)
                if option == "1":
                    if index != -1: print("ID already registered.")
                    else:
                        students.append(read_student(key))
                        save(students)
                        print("Student saved.")
                elif index == -1: print("Student not found.")
                elif option == "3": print_student(students[index])
                else:
                    students[index] = read_student(students[index][0])
                    save(students)
                    print("Student changed and saved.")
            elif option != "0": print("Unknown option.")
        except OSError as error:
            print("Save failed:", error)

if __name__ == "__main__":
    main()
