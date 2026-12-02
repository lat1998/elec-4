# Full name: Marvin [ADD YOUR FULL NAME]
# IV-BSIT C | P3 | 2026-11-22
def add(records):
    new_name = " ".join(input("Enter full name: ").split())
    if not new_name:
        print("Name is blank.")
        return
    keys = set(map(str.casefold, records))
    if new_name.casefold() in keys:
        print("Duplicate entry; nothing added.")
    else:
        records.append(new_name)
        print("Added successfully.")

def remove(records):
    requested = " ".join(input("Enter the full name to remove: ").split()).casefold()
    remaining = [name for name in records if name.casefold() != requested]
    if len(remaining) == len(records):
        print("No student has that name.")
    else:
        records[:] = remaining
        print("Removed successfully.")

def display(records):
    alphabetical = sorted(records, key=str.casefold)
    print("--- Students ---")
    for number, value in enumerate(alphabetical):
        print(str(number + 1) + ". " + value)
    print("Total:", len(records))

def search(records):
    query = input("Search: ").strip().casefold()
    matches = list(filter(lambda name: bool(query) and query in name.casefold(), records))
    display(matches)

def main():
    print("Manuelito Latiza | IV-BSIT C | P3 - Student directory")
    records = []
    option = ""
    while option != "0":
        option = input("1 Register | 2 Unregister | 3 Search | 4 List | 0 Close: ")
        if option == "1": add(records)
        elif option == "2": remove(records)
        elif option == "3": search(records)
        elif option == "4": display(records)
        elif option != "0": print("Please use a valid menu option.")

# The records list holds names, preserving their capitalization.
# A list can hold duplicates, unlike a set.
# The add function makes a case-folded set to reject repeated names.
# Alphabetical display uses a sorted list because a set has no display order.

if __name__ == "__main__":
    main()
