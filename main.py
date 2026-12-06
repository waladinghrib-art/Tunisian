from flask import Flask, render_template, request
from verbs import verb
from conjugation import VerbFormError

app = Flask(__name__)

def front (K, x):
    K = K[::-1]
    K.append(x)
    K = K[::-1]

@app.route("/", methods=["GET", "POST"])
def home():
    error = None
    group = None
    L = []

    if request.method == "POST":
        verb_input = request.form.get("verb_input", "").strip().lower()
        weakness = request.form.get("weakness", "").strip().lower()
        if verb_input:
            try:
                result = verb(verb_input, weakness)
                L = result.L
                a, b, c = L
                front(a, "Past")
                front(b, "Non-past")
                front(c, "Imperative")
                L = [a, b, c]
                group = result.group
            except (ValueError, KeyError, IndexError, VerbFormError):
                error = "Please enter a valid verb or a valid weakness."
        else:
            error = "Please enter a verb."

    return render_template("base.html", html_lang="en", group=group, L=L, error=error)


if __name__ == "__main__":
    app.run(debug=True)