# from flask import Flask, request, jsonify, render_template

# from analyzer.parser import parse_code
# from analyzer.visitor import CodeAnalyzer
# from analyzer.complexity import estimate_complexity
# from analyzer.insight import generate_insights
# from analyzer.suggestion import generate_suggestions

# app = Flask(__name__)


# def analyze_code(code):
#     tree = parse_code(code)

#     if isinstance(tree, tuple):
#         return {"error": tree[1]}

#     analyzer = CodeAnalyzer()
#     analyzer.visit(tree)

#     data = analyzer.get_results()

#     return {
#         "analysis": data,
#         "complexity": estimate_complexity(data),
#         "insights": generate_insights(data),
#         "suggestions": generate_suggestions(data)
#     }


# # ---------- ROUTES ----------

# @app.route("/")
# def home():
#     return render_template("index.html")


# @app.route("/analyze", methods=["POST"])
# def analyze():
#     code = request.json.get("code")
#     result = analyze_code(code)
#     return jsonify(result)


# # ---------- RUN SERVER ----------

# if __name__ == "__main__":
#     app.run(debug=True)

from flask import Flask, request, jsonify, render_template

from analyzer.parser import parse_code
from analyzer.visitor import CodeAnalyzer
from analyzer.complexity import estimate_complexity
from analyzer.insight import generate_insights
from analyzer.suggestion import generate_suggestions

app = Flask(__name__)


def analyze_code(code):
    tree = parse_code(code)

    if isinstance(tree, tuple):
        return {"error": tree[1]}

    analyzer = CodeAnalyzer()
    analyzer.visit(tree)

    data = analyzer.get_results()

    return {
        "analysis": data,
        "complexity": estimate_complexity(data),
        "insights": generate_insights(data),
        "suggestions": generate_suggestions(data)
    }


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/analyze", methods=["POST"])
def analyze():
    code = request.json.get("code")
    return jsonify(analyze_code(code))


if __name__ == "__main__":
    app.run(debug=True)