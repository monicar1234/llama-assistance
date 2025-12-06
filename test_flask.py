from flask import Flask
app = Flask(__name__)

@app.route("/")
def home():
    return "Flask works!"

if __name__ == "__main__":
    print("Starting test Flask...")
    app.run(debug=True, use_reloader=False)
