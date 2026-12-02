import re

def calculate(expression):
    # Regular expression to match numbers and operators
    pattern = r"(\d+|\+|\-|\*|\/|\(|\))"
    # Split the expression into tokens
    tokens = re.findall(pattern, expression)
    
    # Initialize the stack for operators
    stack = []
    
    # Evaluate the expression
    for token in tokens:
        if token.isdigit():
            stack.append(int(token))
        elif token in "+-*/":
            while stack and stack[-1] in "+-*/":
                b = stack.pop()
                a = stack.pop()
                if token == "+":
                    stack.append(a + b)
                elif token == "-":
                    stack.append(a - b)
                elif token == "*":
                    stack.append(a * b)
                elif token == "/":
                    stack.append(a / b)
            stack.append(token)
        elif token == "(":
            stack.append(token)
        elif token == ")":
            while stack[-1] != "(":
                b = stack.pop()
                a = stack.pop()
                if stack[-1] == "+":
                    stack.append(a + b)
                elif stack[-1] == "-":
                    stack.append(a - b)
                elif stack[-1] == "*":
                    stack.append(a * b)
                elif stack[-1] == "/":
                    stack.append(a / b)
            stack.pop()
    
    # The result is the only element left in the stack
    return stack[0]
