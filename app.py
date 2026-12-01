"""
app.py - Simple sentiment analysis website (ISY503 Assessment 3)

Owner: Sheetal (A00232360) - page design by Yuvraj Singh (A00231274)

Run:
    pip install -r requirements.txt
    python app.py            -> open http://127.0.0.1:5000

The main answer comes from the best model (fine-tuned ELECTRA-small). The
Bi-LSTM we trained from scratch is shown underneath for comparison.
"""

import os
import sys

from flask import Flask, jsonify, render_template, request

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "src"))
from predict import load_available  # noqa: E402

app = Flask(__name__)
predictors = load_available()
print("Loaded models:", [p.name for p in predictors])


@app.route("/", methods=["GET", "POST"])
def index():
    text, result, others = "", None, []
    if request.method == "POST":
        text = request.form.get("review", "").strip()
        if text:
            result = predictors[0].predict(text)
            others = [p.predict(text) for p in predictors[1:]]
    return render_template("index.html", text=text, result=result, others=others)


@app.route("/api/predict", methods=["POST"])
def api_predict():
    data = request.get_json(silent=True) or {}
    return jsonify(predictors[0].predict(data.get("text", "")))


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)), debug=False)
