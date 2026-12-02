import operator
import re

def calculate(expression):
    # Define the supported operators
    ops = {
        '+': operator.add,
        '-': operator.sub,
        '*': operator.mul,
        '/': operator.truediv
    }

    # Remove spaces from the expression
    expression = expression.replace(" ", "")

    # Check for balanced parentheses
    if expression.count("(") != expression.count(")"):
        raise ValueError("Unbalanced parentheses")

    # Evaluate the expression
    try:
        result = eval(expression, {"__builtins__": None}, ops)
    except Exception as e:
        raise ValueError("Invalid expression") from e

    return result
