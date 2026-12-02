import re
from ast import literal_eval

def calculate(expression):
    try:
        # Check if the expression contains valid mathematical operations
        if not re.match(r'^[\d\s+*/()-]+$', expression):
            return "Error: Invalid expression"

        # Check for stack overflow
        if len(stack) > 100:
            return "Error: Stack overflow"

        # Evaluate the expression using ast.literal_eval
        result = literal_eval(expression)

    exceptValueError as v:
        return f"Error: Invalid input: {v}"

    return result

def main():
    # Get user input
    expression = input("Enter an arithmetic expression: ")

    # Calculate and print the result
    result = calculate(expression)
    if result is not None:
        print(f"The result of '{expression}' is: {result}")

if __name__ == "__main__":
    main()
