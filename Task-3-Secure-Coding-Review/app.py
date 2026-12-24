
from flask import Flask, request
from markupsafe import escape

app = Flask(__name__)

@app.route("/")
def home():
    return "CodeAlpha Secure Coding Review"

@app.route("/greet")
def greet():
    name = request.args.get("name", "")

    if not name or len(name) > 50:
        return "Invalid name", 400

    return f"Hello, {escape(name)}"

if __name__ == "__main__":
    app.run(debug=False)
