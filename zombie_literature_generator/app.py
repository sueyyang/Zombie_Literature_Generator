from flask import Flask, render_template, jsonify
from generator_core import generate_sentence

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/api/sentence")
def api_sentence():
    return jsonify({"sentence": generate_sentence()})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
