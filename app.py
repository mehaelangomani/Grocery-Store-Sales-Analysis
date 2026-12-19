from flask import Flask, jsonify, render_template

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/api/health")
def health():
    return jsonify({"status": "Backend is running"})

if __name__ == "__main__":
    app.run(debug=True, port=5000)
