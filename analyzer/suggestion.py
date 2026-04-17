def generate_suggestions(data):
    suggestions = []

    loops = data["loops"]
    depth = data["max_nesting"]
    recursion = data["recursive_functions"]
    functions = data["functions"]

    
    if depth >= 2:
        suggestions.append(
            "Nested loops detected → consider using a hashmap (dict) to reduce time complexity from O(n²) to O(n)"
        )

   
    if depth >= 3:
        suggestions.append(
            "High nesting depth → break logic into smaller helper functions to improve readability"
        )

   
    if recursion:
        suggestions.append(
            "Recursion detected → consider memoization or dynamic programming to avoid repeated calculations"
        )

    
    if loops >= 3:
        suggestions.append(
            "Multiple loops detected → check if iterations can be merged or replaced with preprocessing"
        )

  
    for func in functions:
        if func["length"] > 20:
            suggestions.append(
                f"Function '{func['name']}' is long → split into smaller reusable functions"
            )

    
    if not suggestions:
        suggestions.append("Code looks clean → no major optimizations detected")

    return suggestions