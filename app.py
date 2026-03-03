from flask import Flask, render_template, request, redirect, session, jsonify, send_file
from flask_cors import CORS
import os
import sqlite3
import numpy as np
from PIL import Image
from werkzeug.utils import secure_filename
import uuid
import hashlib
import qrcode
from datetime import datetime
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet

try:
    from tensorflow.keras.models import load_model
except:
    load_model = None

app = Flask(__name__)
app.secret_key = "realher_secret"
CORS(app)

UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

# ---------------- LOAD MODEL ----------------
model = None
if load_model:
    try:
        model = load_model("deepfake_model.h5")
        print("✅ Model Loaded Successfully")
    except Exception as e:
        print("❌ Model Loading Failed:", e)
        model = None

# ---------------- DATABASE ----------------
def init_db():
    conn = sqlite3.connect("database.db")
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT,
        password TEXT
    )''')
    conn.commit()
    conn.close()

init_db()

# ---------------- ROUTES ----------------
@app.route("/")
def home():
    return redirect("/login")

@app.route("/login", methods=["GET","POST"])
def login():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        conn = sqlite3.connect("database.db")
        c = conn.cursor()
        c.execute("SELECT * FROM users WHERE username=? AND password=?", (username,password))
        user = c.fetchone()
        conn.close()

        if user:
            session["user"] = username
            return redirect("/dashboard")
        return "Invalid Credentials"

    return render_template("login.html")

@app.route("/register", methods=["POST"])
def register():
    username = request.form["username"]
    password = request.form["password"]

    conn = sqlite3.connect("database.db")
    c = conn.cursor()
    c.execute("INSERT INTO users (username,password) VALUES (?,?)",(username,password))
    conn.commit()
    conn.close()
    return redirect("/login")

@app.route("/dashboard")
def dashboard():
    if "user" not in session:
        return redirect("/login")
    return render_template("dashboard.html")

# ---------------- IMAGE VERIFY + AUTO FIR ----------------
@app.route("/upload", methods=["POST"])
def upload():

    if model is None:
        return jsonify({"error":"Model Not Loaded"})

    file = request.files["file"]
    filename = secure_filename(file.filename)
    filepath = os.path.join(app.config["UPLOAD_FOLDER"], filename)
    file.save(filepath)

    img = Image.open(filepath).resize((128,128))
    img = np.array(img)/255.0
    img = np.expand_dims(img, axis=0)

    prediction = model.predict(img)
    prediction_value = float(np.squeeze(prediction))

    real_percentage = round(prediction_value * 100, 2)
    fake_percentage = round((1 - prediction_value) * 100, 2)

    result = "REAL" if real_percentage > 50 else "FAKE"

    response_data = {
        "real_percentage": real_percentage,
        "fake_percentage": fake_percentage,
        "result": result
    }

    # 🚨 FIR IF FAKE > 60%
    if fake_percentage > 60:

        fir_id = str(uuid.uuid4())[:8]
        date = datetime.now().strftime("%d-%m-%Y %H:%M:%S")

        incident_string = f"{filename}{fake_percentage}{date}"
        incident_hash = hashlib.sha256(incident_string.encode()).hexdigest()

        fir_pdf_path = os.path.join(UPLOAD_FOLDER, f"FIR_{fir_id}.pdf")

        doc = SimpleDocTemplate(fir_pdf_path)
        styles = getSampleStyleSheet()
        elements = []

        elements.append(Paragraph("REALHER CYBER CRIME FIR REPORT", styles['Title']))
        elements.append(Spacer(1, 20))
        elements.append(Paragraph(f"FIR ID: {fir_id}", styles['Normal']))
        elements.append(Paragraph(f"File Name: {filename}", styles['Normal']))
        elements.append(Paragraph(f"Fake Probability: {fake_percentage}%", styles['Normal']))
        elements.append(Paragraph(f"Reported On: {date}", styles['Normal']))
        elements.append(Paragraph(f"Incident Hash: {incident_hash}", styles['Normal']))
        elements.append(Spacer(1, 20))
        elements.append(Paragraph("Status: HIGH RISK DEEPFAKE DETECTED", styles['Normal']))

        doc.build(elements)

        response_data["popup"] = "🚨 FIR GENERATED - HIGH FAKE DETECTED"
        response_data["fir_report"] = f"/uploads/FIR_{fir_id}.pdf"

    else:
        response_data["popup"] = "✅ SAFE - No Need To Worry"

    return jsonify(response_data)

# ---------------- DIGITAL CERTIFICATE ----------------
@app.route("/generate_certificate", methods=["POST"])
def generate_certificate():

    username = session.get("user")

    if not username:
        return jsonify({"error":"Login Required"})

    real_percentage = float(request.json.get("real_percentage"))

    if real_percentage < 80:
        return jsonify({"error":"Certificate allowed only if REAL > 80%"})

    certificate_id = str(uuid.uuid4())[:8]
    date = datetime.now().strftime("%d-%m-%Y %H:%M:%S")

    data_string = f"{username}{certificate_id}{date}"
    blockchain_hash = hashlib.sha256(data_string.encode()).hexdigest()

    qr = qrcode.make(blockchain_hash)
    qr_path = os.path.join(UPLOAD_FOLDER, f"qr_{certificate_id}.png")
    qr.save(qr_path)

    pdf_path = os.path.join(UPLOAD_FOLDER, f"certificate_{certificate_id}.pdf")
    doc = SimpleDocTemplate(pdf_path)
    styles = getSampleStyleSheet()
    elements = []

    elements.append(Paragraph("REALHER DIGITAL IDENTITY CERTIFICATE", styles['Title']))
    elements.append(Spacer(1, 20))
    elements.append(Paragraph(f"User: {username}", styles['Normal']))
    elements.append(Paragraph(f"Certificate ID: {certificate_id}", styles['Normal']))
    elements.append(Paragraph(f"Issued On: {date}", styles['Normal']))
    elements.append(Paragraph(f"Blockchain Hash: {blockchain_hash}", styles['Normal']))
    elements.append(Spacer(1, 20))

    doc.build(elements)

    return jsonify({
        "certificate_id": certificate_id,
        "hash": blockchain_hash,
        "qr_code": f"/uploads/qr_{certificate_id}.png",
        "pdf": f"/uploads/certificate_{certificate_id}.pdf"
    })

@app.route("/uploads/<path:filename>")
def download_file(filename):
    return send_file(os.path.join(UPLOAD_FOLDER, filename), as_attachment=True)

# ---------------- RUN ----------------
if __name__ == "__main__":
    app.run(debug=True)