def estimate_complexity(data):
    loops = data["loops"]
    depth = data["max_nesting"]
    recursion = data["recursive_functions"]

    # ---- RULE 1: Recursion dominates ----
    if recursion:
        return {
            "complexity": "O(2^n)",
            "reason": "Recursive function detected which may lead to exponential time complexity"
        }

    # ---- RULE 2: No loops ----
    if loops == 0:
        return {
            "complexity": "O(1)",
            "reason": "No loops or recursion detected"
        }

    # ---- RULE 3: Based on nesting ----
    if depth == 1:
        return {
            "complexity": "O(n)",
            "reason": "Single loop detected"
        }
    elif depth == 2:
        return {
            "complexity": "O(n^2)",
            "reason": "Two nested loops detected"
        }
    else:
        return {
            "complexity": f"O(n^{depth})",
            "reason": f"{depth} levels of nested loops detected"
        }