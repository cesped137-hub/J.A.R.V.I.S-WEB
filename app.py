import os, io
from flask import Flask, request, jsonify, send_file
import google.generativeai as genai
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

app = Flask(__name__)

genai.configure(api_key=os.environ.get("GEMINI_API_KEY"))
model = genai.GenerativeModel("gemini-3.8-flash")

@app.route("/")
def home():
    return open("index.html", encoding="utf-8").read()

@app.route("/chat", methods=["POST"])
def chat():
    data = request.json
    msg = data.get("mensaje", "").lower()

    if "plano" in msg and "sanitario" in msg:
        return jsonify({"tipo": "plano", "texto": "Listo, tu plano sanitario con medidas exactas.", "link": "/plano-sanitario"})

    if any(p in msg for p in ["presupuesto", "informe", "cotizacion", "contrato", "certificado"]):
        prompt = f"Eres Jarvis, asistente chileno de gasfiteria. Redacta documento formal, claro, con detalle, total y garantia. Pedido: {msg}"
        resp = model.generate_content(prompt)
        buffer = io.BytesIO()
        c = canvas.Canvas(buffer, pagesize=A4)
        y = 800
        c.setFont("Helvetica-Bold", 16)
        c.drawString(50, y, "Documento - JARVIS PRO")
        y -= 30
        c.setFont("Helvetica", 11)
        for linea in resp.text.split("\n"):
            c.drawString(50, y, linea[:110])
            y -= 18
            if y < 50:
                c.showPage()
                y = 800
        c.save()
        buffer.seek(0)
        open("Documento_Jarvis.pdf", "wb").write(buffer.getvalue())
        return jsonify({"tipo": "documento", "texto": resp.text, "link": "/descargar-documento"})

    resp = model.generate_content(f"Eres Jarvis, asistente chileno, responde corto y claro, experto en gasfiteria y SEC: {msg}")
    return jsonify({"tipo": "texto", "texto": resp.text})

@app.route("/plano-sanitario")
def plano():
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(10, 12))
    ax1.set_title("PLANO SANITARIO - VISTA SUPERIOR - Casa 6.00 x 12.20 m")
    ax1.add_patch(plt.Rectangle((0,0), 6, 12.2, fill=False, linewidth=2))
    ax1.add_patch(plt.Rectangle((0,9.2), 3, 3, fill=False, color='blue'))
    ax1.text(0.2, 11, "BANO EN SUITE\nWC 110 - Ducha 75 - Lav 50", fontsize=8)
    ax1.add_patch(plt.Rectangle((0,6.2), 3, 3, fill=False, color='blue'))
    ax1.text(0.2, 8, "BANO\nWC 110 - Ducha 75 - Lav 50", fontsize=8)
    ax1.plot([1.5, 1.5, 6, 6], [7.5, 7.5, 7.5, 0.5], color='blue', linewidth=3)
    ax1.text(3, 7.8, "6.00 m - Pendiente 2%", fontsize=9, color='blue')
    ax1.text(6.2, 4, "12.00 m - Pendiente 2%", fontsize=9, color='blue', rotation=90)
    ax1.text(6.2, 0.2, "CAMARA 0.86m", fontsize=9)
    ax1.set_xlim(-1, 8); ax1.set_ylim(-1, 13); ax1.set_aspect('equal'); ax1.grid(True)
    ax2.set_title("VISTA LATERAL - CORTE - Pendiente 2%")
    ax2.plot([0, 6, 18], [-0.50, -0.62, -0.86], marker='o', linewidth=3, color='blue')
    ax2.text(0, -0.45, "BANO\n0.50 m", ha='center', fontsize=9)
    ax2.text(6, -0.57, "CIMIENTO 30cm\n0.62 m", ha='center', fontsize=9)
    ax2.text(18, -0.81, "CAMARA\n0.86 m", ha='center', fontsize=9)
    ax2.text(3, -0.70, "6 m - Baja 12 cm", ha='center', fontsize=9)
    ax2.text(12, -0.85, "12 m - Baja 24 cm - Total 36 cm", ha='center', fontsize=9)
    ax2.invert_yaxis(); ax2.grid(True)
    plt.tight_layout()
    plt.savefig("plano_sanitario.pdf")
    return send_file("plano_sanitario.pdf", as_attachment=True)

@app.route("/descargar-documento")
def descargar():
    return send_file("Documento_Jarvis.pdf", as_attachment=True)

if __name__ == "__main__":
    app.run()
