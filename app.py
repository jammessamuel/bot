from flask import Flask, render_template, request, jsonify
from main import client  # seu client GenAI

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/ask", methods=["POST"])
def ask():
    data = request.json
    prompt = data.get("prompt", "")
    if not prompt:
        return jsonify({"error": "Prompt vazio"}), 400

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )
    response_text = response.text.strip()
    return jsonify({"response": response_text})

if __name__ == "__main__":
    app.run(debug=True, port=5001)