import operator
import re

def calculate(expression):
    # Определяем операторы и их приоритеты
    ops = {
        '+': operator.add,
        '-': operator.sub,
        '*': operator.mul,
        '/': operator.truediv
    }
    
    # Разбиваем выражение на токены
    tokens = re.findall(r'\d+|\+|\-|\*|\/|\(|\)', expression)
    
    # Функция для вычисления выражения в скобках
    def evaluate(tokens):
        stack = []
        op_stack = []
        i = 0
        while i < len(tokens):
            token = tokens[i]
            if token.isdigit():
                stack.append(int(token))
            elif token == '(':
                op_stack.append(token)
            elif token == ')':
                while op_stack[-1] != '(':
                    apply_operator(op_stack, stack)
                op_stack.pop()  # Удаляем '('
            else:
                while (op_stack and
                       ops[op_stack[-1]] >= ops[token]):
                    apply_operator(op_stack, stack)
                op_stack.append(token)
            i += 1
        while op_stack:
            apply_operator(op_stack, stack)
        return stack[0]
    
    # Функция для применения оператора
    def apply_operator(op_stack, stack):
        operator = ops[op_stack.pop()]
        right = stack.pop()
        left = stack.pop()
        stack.append(operator(left, right))
    
    return evaluate(tokens)
