import ast

class CodeAnalyzer(ast.NodeVisitor):
    def __init__(self):
        self.loops = 0
        self.functions = []
        self.recursive_functions = set()
        
        self.current_function = None
        
        self.nesting_level = 0
        self.max_nesting = 0

        self.loop_lines = []
        self.recursion_lines = set()

    # LOOP DETECTION 

    def visit_For(self, node):
        self.loops += 1
        self.loop_lines.append(node.lineno)

        self.nesting_level += 1
        self.max_nesting = max(self.max_nesting, self.nesting_level)

        self.generic_visit(node)

        self.nesting_level -= 1

    def visit_While(self, node):
        self.loops += 1
        self.loop_lines.append(node.lineno)

        self.nesting_level += 1
        self.max_nesting = max(self.max_nesting, self.nesting_level)

        self.generic_visit(node)

        self.nesting_level -= 1

    #  FUNCTION DETECTION 

    def visit_FunctionDef(self, node):
        self.functions.append({
            "name": node.name,
            "lineno": node.lineno,
            "length": len(node.body)
        })

        prev_function = self.current_function
        self.current_function = node.name

        self.generic_visit(node)

        self.current_function = prev_function

    # RECURSION DETECTION 

    def visit_Call(self, node):
        if isinstance(node.func, ast.Name):
            if node.func.id == self.current_function:
                self.recursive_functions.add(self.current_function)
                self.recursion_lines.add(node.lineno)

        self.generic_visit(node)

    # RESULT

    def get_results(self):
        return {
            "loops": self.loops,
            "functions": self.functions,
            "max_nesting": self.max_nesting,
            "recursive_functions": list(self.recursive_functions),
            "loop_lines": self.loop_lines,
            "recursion_lines": list(self.recursion_lines)
        }