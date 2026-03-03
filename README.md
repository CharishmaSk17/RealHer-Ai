RealHer AI
AI-Powered Deepfake Detection & Digital Identity Verification System
📌 Overview

RealHer AI is an AI-powered web application designed to detect deepfake images and verify digital identity authenticity.
The system analyzes uploaded images and determines whether they are Real or Fake, while also generating a unique digital identity for verified users.

This solution aims to prevent:

Identity fraud

Deepfake misuse

Social media impersonation

Digital identity manipulation

🎯 Problem Statement

With the rapid growth of AI-generated media and deepfake technology, it has become increasingly difficult to distinguish between authentic and manipulated content.

RealHer AI provides a lightweight, scalable, and secure solution to detect image tampering and generate digital identity evidence.

🛠️ Tech Stack
🔹 Frontend

HTML5

CSS3

JavaScript

🔹 Backend

Flask (Python Web Framework)

Flask-CORS

🔹 Database

SQLite

🔹 AI & Processing

NumPy

PIL (Python Imaging Library)

Hashlib (For Digital Fingerprinting)

UUID (Unique Identity Generation)

🧠 Core Features
✅ Deepfake Detection

Upload image

AI-based image analysis

Classifies as Real or Fake

✅ Digital Identity Generation

Generates unique identity using:

UUID

Hash-based fingerprint

Prevents duplicate identity registration

✅ Evidence Storage System

Stores:

Image hash

User ID

Detection result

Maintains verification history

✅ Secure Upload Handling

Secure filename handling

Upload folder protection

Server-side validation

🗂️ Project Structure
RealHerAI/
│
├── app.py
├── database.db
├── requirements.txt
├── templates/
│    └── index.html
├── static/
│    ├── style.css
│    └── logo.png
├── uploads/
└── README.md
⚙️ Installation & Setup
1️⃣ Clone Repository
git clone https://github.com/your-username/RealHerAI.git
cd RealHerAI
2️⃣ Install Dependencies
pip install -r requirements.txt
3️⃣ Run Application
python app.py
4️⃣ Open in Browser
http://127.0.0.1:5000
🔐 How It Works

User uploads an image

Image is processed and converted into numerical format

AI logic analyzes image features

Hash fingerprint is generated

UUID-based digital identity is assigned

Result is stored in SQLite database

User receives classification (Real / Fake)

🛡️ Security Mechanisms

Unique file naming using secure_filename

Hash-based identity verification

Server-side validation

CORS configuration for safe API communication

Database-level evidence storage

🏆 Innovation Highlights

Combines deepfake detection + identity generation

Evidence-based verification system

Lightweight & deployable solution

Suitable for:

Social platforms

Government verification systems

Digital onboarding platforms

📊 Future Improvements

Integration with pretrained models (FaceForensics++, DFDC)

Real-time video deepfake detection

Blockchain-based identity storage

Multi-language support

📜 License

This project is developed for academic and hackathon purposes.



