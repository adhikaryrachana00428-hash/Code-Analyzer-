import ast

def parse_code(code: str):
    """
    Converts raw Python code into an AST.
    """
    try:
        tree = ast.parse(code)
        return tree
    except SyntaxError as e:
        return None, f"Syntax Error: {e}"