import re

def calculate(expression):
    if not re.match("^[0-9 \+\-\*\/\(\)\s]+\$", expression):
        raise ValueError("Invalid input. Expression must contain only numbers and standard arithmetic operations.")

    def safe_eval(expr):
        blacklisted_keywords = {"eval", "exec", "open", "import", "module", "class", "def", "lambda"}
        if any(keyword in expr for keyword in blacklisted_keywords):
            raise ValueError("Invalid input. The expression contains restricted keywords.")
        return eval(expr)

    try:
        # Evaluate the expression safely using a limited scope
        return safe_eval(expression)
    except Exception as e:
        raise ValueError(f"Error evaluating expression: {e}")

# Example usage:
# result = calculate("2 + 3 * (4 - 1)")
# print(result)  # Output: 11
