from flask import Flask, render_template, request
from main import run_agent  # your AI function

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    answer = ""

    if request.method == "POST":
        query = request.form.get("query")

        if query:
            answer = run_agent(query)

    return render_template("index.html", answer=answer)


if __name__ == "__main__":
    app.run(debug=True)