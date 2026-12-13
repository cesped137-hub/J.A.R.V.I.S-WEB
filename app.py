import os
from flask import Flask, request, jsonify, send_file
import requests

app = Flask(__name__)
API_KEY = os.environ.get("GEMINI_API_KEY")

@app.route("/")
def home():
    return send_file("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json() or {}
    msg = data.get("mensaje") or data.get("message") or data.get("prompt") or ""
    if not msg:
        return jsonify({"reply": "Dime algo", "texto": "Dime algo"})
    url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-3.8-flash:generateContent?key={API_KEY}"
    payload = {"contents": [{"parts": [{"text": f"Eres Jarvis, asistente de Cesar, gasfiter en Quillota, Chile. Responde corto y practico. Usuario: {msg}"}]}]}
    try:
        r = requests.post(url, json=payload, timeout=110)
        j = r.json()
        data = r.json()
    if "candidates" not in data or not data["candidates"]:
        texto = f"Gemini bloqueó / sin respuesta: {str(data)[:600]}"
    else:
        texto = data["candidates"][0]["content"]["parts"][0]["text"]
        return jsonify({"reply": texto, "texto": texto})
    except Exception as e:
        return jsonify({"reply": f"Error Gemini: {str(e)[:200]}", "texto": f"Error Gemini: {str(e)[:200]}"})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
