from flask import Flask, render_template_string, request
from calculator.engine import calculate
from calculator.errors import CalculatorError

app = Flask(__name__)

PAGE = """
<!DOCTYPE html>
<html lang="ru">
<head>
    <meta charset="UTF-8">
    <title>Калькулятор для котиков 🐱</title>
    <style>
        body { font-family: sans-serif; background: #fdf6e3; text-align: center; padding: 40px; }
        h1 { color: #333; }
        input { font-size: 24px; padding: 10px; width: 300px; }
        button { font-size: 24px; padding: 10px 20px; cursor: pointer; }
        .result { margin-top: 20px; font-size: 32px; color: #2aa198; }
        .error { margin-top: 20px; font-size: 24px; color: #dc322f; }
        .cat { font-size: 60px; margin-top: 20px; }
    </style>
</head>
<body>
    <h1>Калькулятор для котиков 🐱</h1>
    <form method="post">
        <input name="expr" placeholder="2+3*4" value="{{ expr or '' }}" autofocus>
        <button type="submit">=</button>
    </form>
    {% if result is not none %}
        <div class="result">{{ expr }} = {{ result }}</div>
        <div class="cat">😺 Мяу!</div>
    {% endif %}
    {% if error %}
        <div class="error">{{ error }}</div>
        <div class="cat">😿</div>
    {% endif %}
</body>
</html>
"""


@app.route("/", methods=["GET", "POST"])
def index():
    expr = None
    result = None
    error = None
    if request.method == "POST":
        expr = request.form.get("expr", "")
        try:
            result = calculate(expr)
        except CalculatorError as e:
            error = str(e)
    return render_template_string(PAGE, expr=expr, result=result, error=error)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)