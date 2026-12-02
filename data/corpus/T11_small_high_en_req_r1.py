def evaluate_expression(expression):
    # Split the expression into operands and operators
    tokens = expression.split()

    # Initialize the stack
    stack = []

    # Traverse each token in the expression
    for token in tokens:
        if token.isdigit():
            # If the token is a number, push it onto the stack
            stack.append(int(token))
        elif token == "*" or token == "/":
            # If the token is a multiplication or division, pop the appropriate number(s) from the stack, perform the operation, and push the result back onto the stack
            operand2 = stack.pop()
            operand1 = stack.pop()
            if token == "*":
                stack.append(operand1 * operand2)
            else:
                stack.append(operand1 / operand2)
        else: 
            # If the token is an operator (+ or -), pop the appropriate number(s) from the stack, perform the operation, and push the result back onto the stack
            operand2 = stack.pop()
            operand1 = stack.pop()
            if token == "+":
                stack.append(operand1 + operand2)
            else:
                stack.append(operand1 - operand2)

    # The final result will be the only element left in the stack
    return stack[0]
