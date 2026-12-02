# Full name: Marvin [ADD YOUR FULL NAME]
# IV-BSIT C | P6 | 2026-11-22
# Base: n=0 or n=1 gives 1. Recursive call reduces n by one.
def factorial(n):
    if n > 1:
        smaller = factorial(n - 1)
        return n * smaller
    return 1

# Base: n<2 returns n. Recursive calls add F(n-2) and F(n-1).
def fibonacci(n):
    if n >= 2:
        return fibonacci(n - 2) + fibonacci(n - 1)
    return n

# Base: n<1 gives 0. Recursive call sums the remaining positive numbers.
def sum_numbers(n):
    if n > 0:
        previous = sum_numbers(n - 1)
        return previous + n
    return 0

# Bases: no items gives False; one item compares directly. Recurse into two halves.
def search(items, target):
    size = len(items)
    if size == 0:
        return False
    if size == 1:
        return items[0] == target
    middle = size // 2
    return search(items[:middle], target) or search(items[middle:], target)

def main():
    print("Manuelito Latiza | IV-BSIT C | P6")
    print("Fibonacci starts at F(0)=0, F(1)=1. Enter n from 0 to 20.")
    while True:
        choice = input("1 Factorial | 2 Fibonacci | 3 Sum | 4 Search | 0 Exit: ").strip()
        if choice == "0": break
        try:
            if choice in ("1", "2", "3"):
                n = int(input("n: "))
                if not 0 <= n <= 20: raise ValueError("Use n from 0 to 20.")
                if choice == "1": print("Factorial:", factorial(n))
                elif choice == "2":
                    print("Fibonacci:", fibonacci(n))
                    terms = [fibonacci(i) for i in range(n)]
                    print("First", n, "terms:", terms)
                else: print("Sum:", sum_numbers(n))
            elif choice == "4":
                items = input("List items separated by spaces (maximum 100): ").split()
                if len(items) > 100: raise ValueError("Use at most 100 items.")
                print("Found:", search(items, input("Target: ")))
            else: print("Invalid selection.")
        except ValueError as error:
            print("Input error:", error)

if __name__ == "__main__":
    main()
