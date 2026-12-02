import re

def calculate(expression):
    # Regular expression to match numbers and operators
    pattern = r"(\d+|\+|\-|\*|\/|\(|\))"
    # Split the expression into tokens
    tokens = re.findall(pattern, expression)
    # Initialize the stack for operators
    stack = []
    # Initialize the result
    result = 0
    # Iterate through the tokens
    for token in tokens:
        # If the token is a number, push it onto the stack
        if token.isdigit():
            stack.append(int(token))
        # If the token is an operator, pop two numbers from the stack, apply the operator, and push the result back onto the stack
        elif token in "+-*/":
            b = stack.pop()
            a = stack.pop()
            if token == "+":
                result = a + b
            elif token == "-":
                result = a - b
            elif token == "*":
                result = a * b
            elif token == "/":
                result = a / b
            stack.append(result)
        # If the token is an opening parenthesis, push it onto the stack
        elif token == "(":
            stack.append(token)
        # If the token is a closing parenthesis, pop operators from the stack until an opening parenthesis is encountered, apply the operators, and push the result back onto the stack
        elif token == ")":
            while stack[-1] != "(":
                b = stack.pop()
                a = stack.pop()
                if stack[-1] == "+":
                    result = a + b
                elif stack[-1] == "-":
                    result = a - b
                elif stack[-1] == "*":
                    result = a * b
                elif stack[-1] == "/":
                    result = a / b
                stack.append(result)
            stack.pop()
    # The result should be the only number left on the stack
    return stack[0]
