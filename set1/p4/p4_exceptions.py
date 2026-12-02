# Full name: Marvin [ADD YOUR FULL NAME]
# IV-BSIT C | P4 | 2026-11-22
from pathlib import Path
import math

def divide():
    try:
        top, bottom = float(input("Top number: ")), float(input("Bottom number: "))
        if not all(map(math.isfinite, [top, bottom])):
            raise ValueError
        quotient = top / bottom
    except (ValueError, ZeroDivisionError) as error:
        if isinstance(error, ZeroDivisionError):
            print("Zero cannot be the divisor.")
        else:
            print("Enter valid finite numbers.")
    else:
        print("Quotient =", quotient)
    finally:
        print("Calculation complete.")

def open_text():
    name = input("File name (relative to this program, or full path): ")
    path = Path(name)
    if not path.is_absolute():
        path = Path(__file__).parent / path
    try:
        with open(path, encoding="utf-8") as stream:
            print(stream.read())
    except FileNotFoundError:
        print("Could not find the file.")
    except (OSError, UnicodeError) as error:
        print("File could not be read:", error)

def main():
    print("Manuelito Latiza | IV-BSIT C | P4 - Safe tools")
    tools = {"1": divide, "2": open_text}
    while True:
        try:
            key = input("1 Calculate | 2 Read | 0 End: ")
            if key == "0": break
            if key in tools: tools[key]()
            else: print("Invalid selection. Try again.")
        except (EOFError, KeyboardInterrupt):
            break

if __name__ == "__main__":
    main()
