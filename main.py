"""A small calculator program."""


def add(a: float, b: float) -> float:
    """Return the sum of two numbers."""
    return a + b


def subtract(a: float, b: float) -> float:
    """Return the difference between two numbers."""
    return a - b


def multiply(a: float, b: float) -> float:
    """Return the product of two numbers."""
    return a * b


def divide(a: float, b: float) -> float:
    """Return the result of dividing a by b."""
    if b == 0:
        raise ValueError("Cannot divide by zero.")
    return a / b


def main() -> None:
    """Run the calculator in the terminal."""
    print("Simple Calculator")
    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")

    try:
        choice = input("Choose an operation (1-4): ").strip()
        first = float(input("Enter the first number: "))
        second = float(input("Enter the second number: "))

        operations = {
            "1": ("Result:", add),
            "2": ("Result:", subtract),
            "3": ("Result:", multiply),
            "4": ("Result:", divide),
        }

        if choice not in operations:
            print("Invalid choice. Please select 1, 2, 3, or 4.")
            return

        label, operation = operations[choice]
        print(label, operation(first, second))
    except ValueError as error:
        print("Error:", error)


if __name__ == "__main__":
    main()
