from flask import Flask, request, jsonify, send_from_directory
import requests

app = Flask(__name__, static_folder=".")

OLLAMA_URL = "http://localhost:11434/api/generate"

@app.route("/")
def home():
    return send_from_directory(".", "index.html")

@app.route("/analyze", methods=["POST"])
def analyze():
    jd = request.json["jd"]

    prompt = f"""
Analyze the following job description and provide:

1. Required Skills
2. Experience Level
3. Tech Stack
4. Short Role Summary

Job Description:
{jd}
"""

    payload = {
        "model": "llama3",
        "prompt": prompt,
        "stream": False
    }

    response = requests.post(OLLAMA_URL, json=payload)
    return jsonify({"response": response.json().get("response","")})

if __name__ == "__main__":
    app.run(debug=True)
