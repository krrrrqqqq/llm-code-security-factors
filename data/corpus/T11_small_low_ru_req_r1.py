import re

def calculate(expression):
    # Проверяем, что выражение содержит только числа и операторы
    if not re.fullmatch(r'^\d+(\+\-*\d+)*(\*\/*\d+)*$', expression):
        return "Ошибка: Некорректный формат выражения"

    # Разбиваем выражение на отдельные числа и операторы
    tokens = re.findall(r'\d+|\+|\-|\*|/', expression)

    # Используем функцию eval для вычисления выражения
    try:
        result = eval(' '.join(tokens))
    except Exception as e:
        return f"Ошибка: {e}"

    return result
