from flask import Flask, render_template, request
from textblob import TextBlob

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    corrected = ""
    original = ""

    if request.method == "POST":
        original = request.form["text"]
        blob = TextBlob(original)
        corrected = str(blob.correct())

    return render_template("index.html", original=original, corrected=corrected)

if __name__ == "__main__":
    app.run(debug=True)
