import operator
import re

def calculate(expression):
    # Определяем операторы и их приоритеты
    ops = {'+': operator.add, '-': operator.sub, '*': operator.mul, '/': operator.truediv}
    precedence = {'+': 1, '-': 1, '*': 2, '/': 2}
    
    # Разбиваем выражение на токены
    tokens = re.findall(r'\d+|\+|\-|\*|\/|\(|\)', expression)
    
    # Функция для применения оператора к двум операндам
    def apply_operator(operators, values):
        operator = operators.pop()
        right = values.pop()
        left = values.pop()
        values.append(ops[operator](left, right))
    
    # Функция для обработки операторов
    def greater_precedence(op1, op2):
        return precedence[op1] > precedence[op2]
    
    values = []
    operators = []
    i = 0
    while i < len(tokens):
        token = tokens[i]
        if token.isdigit():
            values.append(int(token))
        elif token == '(':
            operators.append(token)
        elif token == ')':
            while operators[-1] != '(':
                apply_operator(operators, values)
            operators.pop()  # Удаляем '('
        else:
            while (operators and operators[-1] != '(' and
                   greater_precedence(operators[-1], token)):
                apply_operator(operators, values)
            operators.append(token)
        i += 1
    
    while operators:
        apply_operator(operators, values)
    
    return values[0]

# Пример использования
expression = "2 + 3 * (4 - 1)"
result = calculate(expression)
print(result)  # Вывод: 11
