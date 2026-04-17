def generate_insights(data):
    insights = []

    loops = data["loops"]
    depth = data["max_nesting"]
    functions = data["functions"]
    recursion = data["recursive_functions"]

    
    if depth >= 3:
        insights.append(
            f"High nesting depth ({depth}) detected → code may be hard to read and maintain"
        )

    
    if loops >= 3:
        insights.append(
            f"{loops} loops detected → potential performance concerns"
        )

    
    for func in functions:
        if func["length"] > 20:
            insights.append(
                f"Function '{func['name']}' is too long ({func['length']} lines) → consider breaking it down"
            )

    
    if recursion:
        insights.append(
            f"Recursive function(s) detected: {', '.join(recursion)} → may cause stack overflow or high time complexity"
        )

   
    if depth >= 2:
        insights.append(
            "Nested loops detected → can lead to quadratic or worse time complexity"
        )

    return insights