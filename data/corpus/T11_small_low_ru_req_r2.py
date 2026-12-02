import re

def calculate(expression):
    # Проверяем, что выражение содержит только цифры, операторы +, -, *, / и скобки
    if not re.fullmatch(r'^\d+(\+\-*\d+)*(\*\/*\d+)*$', expression):
        return "Неверный формат выражения"

    # Заменяем все пробелы на пустые строки для удобства работы с регулярными выражениями
    expression = expression.replace(' ', '')

    # Рекурсивная функция для вычисления выражения с скобками
    def evaluate(expr):
        # Ищем все скобки в выражении
        open_brackets = []
        close_brackets = []
        for i, char in enumerate(expr):
            if char == '(':
                open_brackets.append(i)
            elif char == ')':
                close_brackets.append(i)

        # Рекурсивно вычисляем выражение внутри каждой пары скобок
        for open_bracket, close_bracket in zip(open_brackets, close_brackets):
            expr_inside_brackets = expr[open_bracket + 1:close_bracket]
            result_inside_brackets = evaluate(expr_inside_brackets)
            expr = expr[:open_bracket] + str(result_inside_brackets) + expr[close_bracket + 1:]

        # Рекурсивно вычисляем выражение без скобок
        return evaluate(expr)

    # Вычисляем результат выражения
    result = evaluate(expression)
    return result
