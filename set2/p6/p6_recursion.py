#Armel Meinard Y. Cruz
#IV BSIT B
#p6_recursion.py
#12/5/2026



def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)



def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)



def fibonacci_terms(n):
    if n <= 0:
        return []
    return fibonacci_terms(n - 1) + [fibonacci(n - 1)]


def sum_numbers(n):
    if n == 0:
        return 0
    return n + sum_numbers(n - 1)


def search(items, target):
    if not items:
        return False
    if items[0] == target:
        return True
    return search(items[1:], target)


def read_int(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Please enter a whole number.")


def run_factorial():
    n = read_int("Enter a non-negative integer to calculate its factorial: ")
    print(f"{n}! = {factorial(n)}")

def run_fibonacci():
    n = read_int("How many Fibonacci terms would you like to generate? ")
    print(f"First {n} term(s): {fibonacci_terms(n)}")

def run_fibonacci_number():
    n = read_int("Enter the position of the Fibonacci number (starting at 0): ")
    print(f"Fibonacci({n}) = {fibonacci(n)}")

def run_sum():
    n = read_int("Enter the last number to include in the sum (starting from 1): ")
    print(f"Sum of 1 to {n} = {sum_numbers(n)}")

def run_search():
    raw_items = input("Enter the list of items, separated by commas: ")
    items = [item.strip() for item in raw_items.split(",") if item.strip()]

    target = input("Enter the item you want to search for: ").strip()

    if search(items, target):
        print(f"'{target}' is in the list.")
    else:
        print(f"'{target}' is not in the list.")


def main():
    while True:
        print("\n=== Recursion Menu ===")
        print("1. Calculate Factorial")
        print("2. Generate Fibonacci Sequence")
        print("3. Calculate Fibonacci Number")
        print("4. Calculate Sum from 1 to n")
        print("5. Search for an Item")
        print("6. Exit")

        choice = input("Enter your choice (1-6): ").strip()

        try:
            if choice == "1":
                run_factorial()
            elif choice == "2":
                run_fibonacci()
            elif choice == "3":
                run_fibonacci_number()
            elif choice == "4":
                run_sum()
            elif choice == "5":
                run_search()
            elif choice == "6":
                print("Thank you for using the program!")
                break
            else:
                print("Invalid choice. Please enter a number from 1 to 6.")

        except RecursionError:
            print("Error: Input is too large for recursion.")


if __name__ == "__main__":
    main()
