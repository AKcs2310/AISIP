# AI System Intelligence Platform (AISIP)

An **AI-powered Linux system observability platform** that collects kernel-level telemetry, performs real-time machine learning-based risk prediction, and visualizes system health through an interactive web dashboard.

This project integrates **Operating Systems, Machine Learning, Backend APIs, and Frontend Visualization** into a unified intelligent monitoring system.

---

## 🔍 Motivation

Traditional system monitors display raw metrics but lack **intelligence**. This project introduces an AI-driven layer that not only observes system behavior but also **predicts high-load risk conditions** using machine learning, enabling proactive system management.

---

## 🏗️ System Architecture

+-------------------+
| Linux Kernel |
| (/proc FS) |
+-------------------+
|
v
+-------------------+
| System Engine |
| (C++) |
| - CPU Usage |
| - Memory Usage |
| - Process List |
+-------------------+
|
v
+-------------------+
| AI Engine |
| (Python + ML) |
| - Feature Extract|
| - Risk Classifier|
+-------------------+
|
v
+-------------------+
| FastAPI Server |
| REST Endpoints |
+-------------------+
|
v
+-------------------+
| Web Dashboard |
| (HTML + CSS + |
| Chart.js) |
+-------------------+

---

## 🧠 Core Features

- 🔍 Kernel-level telemetry via `/proc` filesystem
- 🤖 Machine Learning risk prediction (Random Forest)
- 🌐 REST API using FastAPI
- 📊 Live CPU & Memory graphs (Chart.js)
- 🧾 Top running process visualization
- 🚦 AI-based system health status indicator
- 🔁 Real-time auto-refresh dashboard

---

## 🛠️ Technology Stack

| Layer | Technology |
|------|------------|
| System Layer | C++ (Linux `/proc` FS) |
| AI Layer | Python, Pandas, Scikit-learn |
| API Layer | FastAPI, Uvicorn |
| Frontend | HTML, CSS, JavaScript, Chart.js |
| OS | Linux |

---

## 📁 Project Structure


---

## 🧠 Core Features

- 🔍 Kernel-level telemetry via `/proc` filesystem
- 🤖 Machine Learning risk prediction (Random Forest)
- 🌐 REST API using FastAPI
- 📊 Live CPU & Memory graphs (Chart.js)
- 🧾 Top running process visualization
- 🚦 AI-based system health status indicator
- 🔁 Real-time auto-refresh dashboard

---

## 🛠️ Technology Stack

| Layer | Technology |
|------|------------|
| System Layer | C++ (Linux `/proc` FS) |
| AI Layer | Python, Pandas, Scikit-learn |
| API Layer | FastAPI, Uvicorn |
| Frontend | HTML, CSS, JavaScript, Chart.js |
| OS | Linux |

---

## 📁 Project Structure


---

## 🧠 Core Features

- 🔍 Kernel-level telemetry via `/proc` filesystem
- 🤖 Machine Learning risk prediction (Random Forest)
- 🌐 REST API using FastAPI
- 📊 Live CPU & Memory graphs (Chart.js)
- 🧾 Top running process visualization
- 🚦 AI-based system health status indicator
- 🔁 Real-time auto-refresh dashboard

---

## 🛠️ Technology Stack

| Layer | Technology |
|------|------------|
| System Layer | C++ (Linux `/proc` FS) |
| AI Layer | Python, Pandas, Scikit-learn |
| API Layer | FastAPI, Uvicorn |
| Frontend | HTML, CSS, JavaScript, Chart.js |
| OS | Linux |

---

## 📁 Project Structure


---

## 🧠 Core Features

- 🔍 Kernel-level telemetry via `/proc` filesystem
- 🤖 Machine Learning risk prediction (Random Forest)
- 🌐 REST API using FastAPI
- 📊 Live CPU & Memory graphs (Chart.js)
- 🧾 Top running process visualization
- 🚦 AI-based system health status indicator
- 🔁 Real-time auto-refresh dashboard

---

## 🛠️ Technology Stack

| Layer | Technology |
|------|------------|
| System Layer | C++ (Linux `/proc` FS) |
| AI Layer | Python, Pandas, Scikit-learn |
| API Layer | FastAPI, Uvicorn |
| Frontend | HTML, CSS, JavaScript, Chart.js |
| OS | Linux |

---

## 📁 Project Structure

aispm/
│
├── system_engine/
│ ├── main.cpp
│ ├── system_monitor
│ └── system_data.json
│
├── ai_engine/
│ ├── predictor.py
│ └── dataset.csv
│
├── web/
│ ├── api.py
│ └── index.html
│
├── venv/
├── README.md
└── .gitignore

---

## ⚙️ Installation & Setup

### 1️⃣ Clone Repository
```bash
git clone https://github.com/<your-username>/AISIP.git
cd AISIP
2️⃣ Setup Python Environment
python3 -m venv venv
source venv/bin/activate
pip install fastapi uvicorn pandas scikit-learn matplotlib
▶️ Running the System
Terminal 1 — System Engine
cd system_engine
g++ -std=c++17 main.cpp -o system_monitor
while true; do ./system_monitor; sleep 2; done
Terminal 2 — AI Engine
cd ai_engine
source ../venv/bin/activate
python predictor.py
Terminal 3 — API Server
cd web
source ../venv/bin/activate
uvicorn api:app --reload
Open Dashboard
file:///home/<your-username>/aispm/web/index.html
📊 API Endpoints
Endpoint	Description
/system	Returns live CPU, memory, and process data
/prediction	Returns AI risk classification
🔬 Machine Learning Approach

Model: Random Forest Classifier

Features:

CPU Usage %

Memory Usage (MB)

Process Count

Output:

0 → Normal System State

1 → High Load Risk

🚀 Future Enhancements

1.Explainable AI (SHAP-based predictions)

2.AI-controlled process termination

3.Distributed multi-node monitoring

4.Time-series forecasting (LSTM)

5.User authentication & role-based permissions

6.Historical system performance database

💼 Resume Description

Developed an AI-powered Linux system intelligence platform integrating kernel-level telemetry, machine learning-based risk classification, REST APIs, and a real-time web dashboard to proactively monitor system health and visualize CPU, memory, and process behavior.

📜 License

This project is open-source and intended for academic, research, and learning purposes.


---

# 📌 STEP 4 — Create GitHub Repo

1. Go to: https://github.com
2. Click **New Repository**
3. Name:


AISIP

4. Description:


AI-powered Linux system intelligence platform for real-time telemetry, ML-based risk prediction, and web-based observability

5. Click **Create**

---

# 🔗 STEP 5 — Push Code to GitHub

Copy repo URL, then run:
```bash
git add .
git commit -m "Initial commit: AI System Intelligence Platform"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/AISIP.git
git push -u origin main