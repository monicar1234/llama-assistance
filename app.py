from flask import Flask, render_template, request, jsonify
from assistance import run_command

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/ask", methods=["POST"])
def ask():
    data = request.get_json()
    user_text = data.get("message", "")
    reply = run_command(user_text)
    return jsonify({"response": reply})

if __name__ == "__main__":
    print("Starting Flask server...")
    app.run(debug=True, port=8000)

