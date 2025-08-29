from flask import Flask, render_template, request, redirect, url_for
import os
from datetime import datetime

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "clave_super_secreta_123")

UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# Página principal
@app.route("/", methods=["GET", "POST"])
def index():
    resultado = None
    monto = 200000
    cuotas = 1
    if request.method == "POST":
        monto = int(request.form.get("monto", 200000))
        cuotas = int(request.form.get("cuotas", 1))
        tasa = 0.02  # tasa simulada 2% mensual
        resultado = round((monto * (1 + tasa*cuotas)) / cuotas, 2)
    return render_template("index.html", resultado=resultado, monto=monto, cuotas=cuotas,
                           EMAIL_CONTACTO=os.environ.get("EMAIL_CONTACTO"),
                           TELEGRAM_CONTACTO=os.environ.get("TELEGRAM_CONTACTO"),
                           FACEBOOK_CONTACTO=os.environ.get("FACEBOOK_CONTACTO"),
                           NUMERO_CONTACTO=os.environ.get("NUMERO_CONTACTO"))

# Admin
@app.route("/admin")
def admin():
    archivos = []
    for f in os.listdir(UPLOAD_FOLDER):
        archivos.append(f)
    return render_template("admin.html", archivos=archivos)

# Subir documentos
@app.route("/selfie", methods=["POST"])
def selfie():
    tipo = request.form.get("tipo")
    archivo = request.files["selfie"]
    if archivo:
        filename = f"{tipo}_{datetime.now().strftime('%Y%m%d%H%M%S')}_{archivo.filename}"
        archivo.save(os.path.join(UPLOAD_FOLDER, filename))
    return redirect(url_for("index"))

if __name__ == "__main__":
    app.run(debug=True)
