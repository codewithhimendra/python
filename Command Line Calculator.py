# Command Line Calculator

def add(x, y):
    return x + y

def subtract(x, y):
    return x - y

def multiply(x, y):
    return x * y

def divide(x, y):
    if y == 0:
        return "Error: Division by zero is undefined."
    return x / y

def power(x, y):
    return x ** y

def modulus(x, y):
    return x % y

def calculator():
    print("Simple Command Line Calculator")
    print("Supported operations: +, -, *, /, ** (power), % (modulus)")
    print("Type 'exit' to quit.")

    while True:
        operation = input("\nEnter your operation (or type 'exit' to quit): ").strip().lower()
        
        if operation == 'exit':
            print("Exiting the calculator. Goodbye!")
            break
        
        if operation not in ['+', '-', '*', '/', '**', '%']:
            print("Invalid operation! Please choose from +, -, *, /, **, %.")
            continue

        try:
            x = float(input("Enter the first number: "))
            y = float(input("Enter the second number: "))
        except ValueError:
            print("Invalid input! Please enter valid numbers.")
            continue

        if operation == '+':
            result = add(x, y)
        elif operation == '-':
            result = subtract(x, y)
        elif operation == '*':
            result = multiply(x, y)
        elif operation == '/':
            result = divide(x, y)
        elif operation == '**':
            result = power(x, y)
        elif operation == '%':
            result = modulus(x, y)
        
        print(f"The result of {x} {operation} {y} is: {result}")

# Run the calculator
if __name__ == "__main__":
    calculator()
