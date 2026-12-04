# Armel Meinard Y. Cruz
# IV-BSIT-B
# Activity: P4 - Exception Handling
# Date: November 29,2026


def division():
    print("\n[ DIVISION ]")

    try:
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))
        result = num1 / num2

    except ValueError:
        print("Error: Please enter valid numbers.")

    except ZeroDivisionError:
        print("Error: Cannot divide by zero.")

    else:
        print(f"Result: {result}")

    finally:
        print("Division operation finished.")


def open_file():
    print("\n[ OPEN FILE ]")

    filename = input("Enter file name: ")

    try:
        with open(filename, "r") as file:
            content = file.read()

    except FileNotFoundError:
        print("Error: File not found.")

    else:
        print(f"\nFile: {filename}")
        print("\nFile Contents:")
        print(content)

    finally:
        print("File operation finished.")


def main():
    while True:
        print("\n" + "=" * 35)
        print("       EXCEPTION HANDLER")
        print("=" * 35)
        print("[1] Division")
        print("[2] Open File")
        print("[3] Exit")

        choice = input("\nSelect an option: ")

        if choice == "1":
            division()

        elif choice == "2":
            open_file()

        elif choice == "3":
            print("Exiting program.")
            break

        else:
            print("Error: Invalid menu choice. Please try again.")

        input("\nPress Enter to continue...")


if __name__ == "__main__":
    main()
