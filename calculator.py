"""A simple calculator that adds two numbers."""


def add(a, b):
    """Return the sum of two numbers."""
    return a + b


def main():
    print("Python Addition Calculator")

    try:
        a = float(input("Enter first number: "))
        b = float(input("Enter second number: "))
        print("Result:", add(a, b))
    except ValueError:
        print("Error: please enter numbers only.")


if __name__ == "__main__":
    main()
