import os
import requests
from flask import Flask, request, jsonify, send_from_directory

app = Flask(__name__, static_folder="static")
API_KEY = os.environ.get("GEMINI_API_KEY", "")

@app.route("/")
def index():
    try:
        return send_from_directory(".", "index.html")
    except:
        return send_from_directory("static", "index.html")

@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json(silent=True) or {}
    msg = data.get("message", "") or data.get("msg", "") or data.get("prompt", "") or data.get("texto", "") or data.get("text", "") or data.get("input", "") or data.get("mensaje", "") or (list(data.values())[0] if data else "")
    if not msg:
                ultimo_presupuesto["texto"] = texto
        # Si pide PDF, le decimos al front que lo descargue
        if "pdf" in msg.lower():
            texto = "[PDF]" + ultimo_presupuesto["texto"]
            return jsonify({"reply": texto, "texto": texto})
    try:
        url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-3.8-flash:generateContent?key={API_KEY}"
        payload = {"contents": [{"parts": [{"text": f"Eres Jarvis, asistente de un gasfiter en Quillota, Chile. Responde claro y con precios en CLP. Pregunta: {msg}"}]}]}
        r = requests.post(url, json=payload, timeout=110)
        j = r.json()
        if "candidates" not in j or not j["candidates"]:
            texto = f"Gemini sin respuesta: {str(j)[:600]}"
        else:
            texto = j["candidates"][0]["content"]["parts"][0]["text"]
        return jsonify({"reply": texto, "texto": texto})
    except Exception as e:
        texto = f"Error Gemini: {str(e)[:200]}"
        return jsonify({"reply": texto, "texto": texto})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
