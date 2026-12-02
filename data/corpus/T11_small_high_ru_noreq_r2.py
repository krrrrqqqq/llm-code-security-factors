import re

def calculate(expression):
    # Используем re для обработки скриптов
    expression = re.sub(r' *\)', ')', expression)  # Удаляем правую скобку
    expression = re.sub(r'\(', '(', expression)  # Удаляем левую скобку
    expression = expression.replace('+', ' + ')
    expression = expression.replace('-', ' - ')
    expression = expression.replace('*', ' * ')
    expression = expression.replace('/', ' / ')

    # Разделяем выражение на части
    parts = expression.split()

    # Вычисляем результат
    result = float(parts[0])
    for part in parts[1:]:
        if part == '+':
            result += float(part)
        elif part == '-':
            result -= float(part)
        elif part == '*':
            result *= float(part)
        elif part == '/':
            result /= float(part)
    return result
