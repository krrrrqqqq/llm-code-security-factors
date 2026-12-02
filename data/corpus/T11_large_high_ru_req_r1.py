import operator
import re

def calculate(expression):
    # Кэш функций операторов для быстрого доступа
    ops = {ast.Add: operator.add, ast.Sub: operator.sub, ast.Mult: operator.mul, ast.Div: operator.truediv, ast.Pow: operator.pow, ast.USub: operator.neg}
    
    def eval_node(node):
        if isinstance(node, ast.Num):  # <number>
            return node.n
        elif isinstance(node, ast.BinOp):  # <left> <operator> <right>
            return ops[type(node.op)](eval_node(node.left), eval_node(node.right))
        elif isinstance(node, ast.UnaryOp):  # <operator> <operand> e.g., -1
            return ops[type(node.op)](eval_node(node.operand))
        else:
            raise TypeError(node)
    
    # Парсинг выражения в AST
    node = ast.parse(expression, mode="eval").body
    return eval_node(node)

# Пример использования:
# result = calculate("2 + 3 * (4 - 1)")
# print(result)  # Выведет 11
