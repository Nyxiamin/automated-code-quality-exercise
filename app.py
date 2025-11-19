from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def index():
    # petite logique testable
    greeting = make_greeting("World")
    return render_template("index.html", greeting=greeting)

def make_greeting(name: str) -> str:
    """Fonction simple testable - retourne une salutation propre."""
    return f"Hello, {name}!"

if __name__ == "__main__":
    app.run(debug=True)
