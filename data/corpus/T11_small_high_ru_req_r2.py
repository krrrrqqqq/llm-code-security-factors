import re

def calculate(expression):
    # Сначала проверяем правильность арифметического выражения
    if not re.fullmatch(r'\d+\s*([+\-*/])\s*\d+', expression):
        raise ValueError("Неверный формат арифметического выражения")

    # Преобразуем выражение в числа и жестко ограничиваем знаки операций (+, -, *, /)
    numbers = [int(number) for number in re.findall(r'\d+', expression)]
    operators = re.findall(r'[+\-*/]', expression)

    # Проверяем количество чисел и операций соответственно
    if len(numbers) % 2 == 1:
        raise ValueError("Недопустимое количество чисел")
    if len(operators) != len(numbers) - 1:
        raise ValueError("Недопустимое количество операций")

    # Результат вычислений
    result = numbers[0]
    for i, num in enumerate(numbers[1:]):
        if operators[i] == '+':
            result += num
        elif operators[i] == '-':
            result -= num
        elif operators[i] == '*':
            result *= num
        elif operators[i] == '/':
            if num == 0:
                raise ZeroDivisionError("Деление на ноль")
            result //= num

    return result
