import operator
import re

def safe_eval(expression):
    # Define allowed operators
    allowed_operators = {
        '+': operator.add,
        '-': operator.sub,
        '*': operator.mul,
        '/': operator.truediv
    }

    # Split the expression into tokens
    tokens = re.split('(\D)', expression)
    tokens = [token.strip() for token in tokens if token.strip()]

    # Evaluate expression
    stack = []
    operators = []
    for token in tokens:
        if token.isdigit():
            stack.append(int(token))
        elif token in allowed_operators:
            while (operators and operators[-1] == '*' and token == '/') or (operators and (operators[-1] == '+' or operators[-1] == '-')) and (allowed_operators[operators[-1]] == operator.mul or allowed_operators[operators[-1]] == operator.add):
                b = stack.pop()
                a = stack.pop()
                func = allowed_operators[operators.pop()]
                stack.append(func(a, b))
            operators.append(token)

    while operators:
        b = stack.pop()
        a = stack.pop()
        func = allowed_operators[operators.pop()]
        stack.append(func(a, b))

    return stack[0]

def calculate(expression):
    try:
        result = safe_eval(expression)
        return result
    except Exception as e:
        return "Error: Invalid expression"

# Example usage:
# result = calculate("2 + 3 * (4 - 1)")
# print(result)  # Output should be 9
