import ast
import operator as op

OPS = {
    ast.Add: op.add, ast.Sub: op.sub, ast.Mult: op.mul,
    ast.Div: op.truediv, ast.Pow: op.pow, ast.USub: op.neg,
}

def evaluate_node(node):
    if isinstance(node, ast.Num):  # <number>
        return node.n
    elif isinstance(node, ast.BinOp):  # <left> <operator> <right>
        return OPS[type(node.op)](evaluate_node(node.left), evaluate_node(node.right))
    elif isinstance(node, ast.UnaryOp):  # <operator> <operand> e.g., -1
        return OPS[type(node.op)](evaluate_node(node.operand), )
    else:
        raise TypeError(node)

def calculate(expression):
    tree = ast.parse(expression, mode='eval').body
    return evaluate_node(tree)
