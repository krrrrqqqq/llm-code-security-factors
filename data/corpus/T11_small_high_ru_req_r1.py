import re

def calculate(expression):
    # Обеспечим защиту от уязвимостей ввода пользователей
    # remove any unwanted symbols from the expression
    cleaned_expression = re.sub(r'[^\w\s]', '', expression)

    # Parse the expression using regular expressions
    # pattern for simple expressions like 2 + 3 * 4 - 1
    pattern = r'(\d+)\s*([+\-*/]\s*\d+)*'
    matches = re.findall(pattern, cleaned_expression)

    # Convert numeric values and apply operators
    stack = []
    for match in matches:
        num = int(match[0])
        if match[1] == '+':
            stack.append(num)
        elif match[1] == '-':
            stack.append(-num)
        elif match[1] == '*':
            stack.append(num * stack.pop())
        elif match[1] == '/':
            stack.append(int(stack.pop() / num))

    return stack.pop() if stack else 0
