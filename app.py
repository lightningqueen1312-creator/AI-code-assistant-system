from flask import Flask, render_template, request, jsonify

from ai_engine import ask_ai

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/ask", methods=["POST"])
def ask():
    prompt = request.json["prompt"]
    answer = ask_ai(prompt)
    return jsonify({"response": answer})

if __name__ == "__main__":
    app.run(debug=True)