import os
from flask import Flask, render_template, request
from helpers.verbs import verb
from helpers.conjugation import VerbFormError

app = Flask(__name__)

#def front (K, x): K = [x*2] + K

@app.route("/", methods=["GET", "POST"])
def home():
    error = None
    group = None
    L = []
    override = False

    if request.method == "POST":
        verb_input = request.form.get("verb_input", "").strip().lower()
        weakness = request.form.get("weakness", "").strip().lower()
        override = request.form.get("override") == "1"
        if verb_input:
            try:
                result = verb(verb_input, weakness, override)
                group = result.group
                L = result.L
                #a, b, c = L
                #front(a, "Past")
                #front(b, "Non-past")
                #front(c, "Imperative")
                #L = [a, b, c]
            except (ValueError, KeyError, IndexError, VerbFormError):
                error = "Please enter a valid verb or valid weakness."
        else:
            error = "Please enter a verb."

    return render_template("index.html", html_lang="en", group=group, L=L, error=error, override=override)


if __name__ == "__main__":
    app.run(debug=os.environ.get("FLASK_DEBUG") == "1")