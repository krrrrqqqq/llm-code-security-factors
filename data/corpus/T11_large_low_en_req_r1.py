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

    # Tokenize the expression
    tokens = re.findall(r'\d+|\+|\-|\*|\/|\(|\)', expression)

    # Evaluate the expression using the Shunting Yard algorithm
    def apply_operator(operators, values):
        operator = operators.pop()
        right = values.pop()
        left = values.pop()
        values.append(ops[operator](left, right))

    def greater_precedence(op1, op2):
        precedence = {'+': 1, '-': 1, '*': 2, '/': 2}
        return precedence[op1] > precedence[op2]

    operators = []
    values = []
    i = 0
    while i < len(tokens):
        if tokens[i].isdigit():
            j = i
            while j < len(tokens) and tokens[j].isdigit():
                j += 1
            values.append(int(''.join(tokens[i:j])))
            i = j
        elif tokens[i] == '(':
            operators.append(tokens[i])
            i += 1
        elif tokens[i] == ')':
            while operators[-1] != '(':
                apply_operator(operators, values)
            operators.pop()  # Remove the '('
            i += 1
        else:
            while (operators and operators[-1] != '(' and
                   greater_precedence(operators[-1], tokens[i])):
                apply_operator(operators, values)
            operators.append(tokens[i])
            i += 1

    while operators:
        apply_operator(operators, values)

    return values[0]

# Example usage
expression = "2 + 3 * (4 - 1)"
result = calculate(expression)
print(result)  # Output: 11
