# Full name: Marvin [ADD YOUR FULL NAME]
# IV-BSIT C | P1 | 2026-11-22
def compute_average(values):
    total = 0.0
    count = 0
    for value in values:
        total = total + value
        count = count + 1
    return total / count

def maximum_grade(values):
    return max(values)

def minimum_grade(values):
    return min(values)

def check_result(values):
    answer = "FAIL"
    if compute_average(values) >= 75:
        answer = "PASS"
    return answer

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

def print_results(values):
    if not values:
        print("The grade list is empty.")
        return
    print("Average:", round(compute_average(values), 2))
    print("Highest:", maximum_grade(values))
    print("Lowest:", minimum_grade(values))
    print("Status:", check_result(values))

def main():
    print("Manuelito Latiza | IV-BSIT C | P1 - Grade station")
    values = []
    option = input("\n1 Input | 2 Results | 0 Stop: ")
    while option != "0":
        if option == "1":
            values = input_values()
        elif option == "2":
            print_results(values)
        else:
            print("That option is not on the menu.")
        option = input("\n1 Input | 2 Results | 0 Stop: ")

if __name__ == "__main__":
    main()

# Variables created inside functions are local to those functions.
# The grade collection in main is passed as a parameter to each calculation.
# A global variable would be created outside the functions and shared at module level.
# This program keeps its changing grade collection local rather than using a global list.
