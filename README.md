# 🛍️ Purplle Store Intelligence System

## 🚀 Overview

Purplle Store Intelligence System is an AI-powered retail analytics platform that transforms CCTV footage into actionable business insights.

Using Computer Vision and AI, the system detects customers, tracks their movement inside the store, analyzes occupancy, queue length, dwell time, and generates heatmaps to help store managers optimize operations and customer experience.

---

## 🎯 Problem Statement

Retail stores often lack real-time visibility into customer behavior and store performance.

Store managers need answers to questions such as:

* How many customers are currently inside the store?
* Are checkout queues becoming too long?
* Which areas receive the highest customer traffic?
* How long do customers stay inside the store?
* When does crowd congestion occur?

Traditional solutions require expensive hardware and manual monitoring.

---

## 💡 Solution

Purplle Store Intelligence System leverages AI-powered Computer Vision to automatically monitor store activity using existing CCTV infrastructure.

The system detects and tracks customers in real time and generates valuable business metrics such as:

* Occupancy Monitoring
* Entry & Exit Counting
* Queue Detection
* Dwell Time Analytics
* Heatmap Analytics
* Live Alerts

---

## ✨ Key Features

### 👥 Person Detection

* YOLOv8-based real-time customer detection.

### 🎯 Multi-Object Tracking

* ByteTrack-based tracking for maintaining customer identities across frames.

### 🚪 Entry & Exit Detection

* Automatically counts customers entering and leaving the store.

### 📊 Occupancy Monitoring

* Calculates live occupancy inside the store.

### ⏳ Dwell Time Analytics

* Measures how long customers remain inside the store.

### 🛒 Queue Detection

* Monitors checkout queues using predefined queue zones.

### 🔥 Heatmap Analytics

* Generates store heatmaps showing customer movement density.

### 🚨 Smart Alerts

* Crowd surge detection.
* Over-capacity monitoring.
* Queue congestion alerts.

### 📈 Interactive Dashboard

* Real-time analytics dashboard built using React.

---

## 🏗️ System Architecture

```text
Store Camera
      │
      ▼
YOLOv8 Person Detection
      │
      ▼
ByteTrack Multi-Object Tracking
      │
      ▼
Analytics Engine
 ├── Occupancy
 ├── Entry/Exit Counting
 ├── Queue Detection
 ├── Dwell Time
 └── Heatmap Generation
      │
      ▼
PostgreSQL Database
      │
      ▼
FastAPI Backend
      │
      ▼
React Dashboard
```

---

## 🛠️ Tech Stack

### Computer Vision

* YOLOv8
* OpenCV
* ByteTrack
* Supervision

### Backend

* FastAPI
* SQLAlchemy

### Database

* PostgreSQL

### Frontend

* React
* Axios
* Recharts

### Deployment

* Docker
* Docker Compose

---

## 📊 Dashboard Metrics

The dashboard provides:

* Current Occupancy
* Total Entries
* Total Exits
* Queue Count
* Average Dwell Time
* Occupancy Trend Graph
* Live Alerts
* Heatmap Visualization

---

## 📸 Screenshots

### Dashboard

*Add screenshot here*

### Occupancy Analytics

*Add screenshot here*

### Queue Detection

*Add screenshot here*

### Heatmap Analytics

*Add screenshot here*

---

## 🐳 Docker Setup

### Build Containers

```bash
docker compose build
```

### Start Services

```bash
docker compose up
```

### Backend

```text
http://localhost:8000
```

### API Documentation

```text
http://localhost:8000/docs
```

### Frontend Dashboard

```text
http://localhost:5173
```

---

## ⚙️ Local Setup

### Backend

```bash
cd backend

pip install -r requirements.txt

uvicorn main:app --reload
```

### Frontend

```bash
cd dashboard

npm install

npm run dev
```

### Tracker Service

```bash
cd cv_service

python tracker.py
```

---

## 📈 Future Scope

* Multi-camera support
* Customer segmentation
* Shelf engagement analytics
* Predictive crowd forecasting
* Edge AI deployment
* Real-time notifications
* Cloud deployment (AWS/Azure/GCP)

---

## 👨‍💻 Author

**Durgesh Patel**

Software Developer | AI & ML Engineer

B.Tech — Computer Science Engineering (AI & ML), RGPV University (2022–2026)
Baderia Global Institute of Engineering & Management | CGPA: 7.7/10

Passionate about AI, Computer Vision, Agentic AI Systems, and Full-Stack Development. Currently building production-grade AI solutions at the intersection of Computer Vision and scalable web applications.

### 🏆 Certifications & Achievements

* 🥇 **Amazon ML Summer School 2025** — Nationally selected for advanced ML training by Amazon India.
* 🎓 **AI Engineer Certification** — AICTE TechSaksham (Microsoft & SAP CSR Initiative), 2025.

### 💼 Experience

* **Software Developer Intern** — Panthera Technologies, Mohali (Sep 2025 – Oct 2025)
  * Shipped 3 production-grade web apps (Next.js/React) serving 1,000+ active users.
  * Improved performance by 40% via code-splitting, lazy loading, and bundle optimization.

* **AI Engineer Intern** — AICTE TechSaksham, Microsoft & SAP CSR Initiative (Jan 2025 – Mar 2025)
  * Built an NLP healthcare chatbot with 85% intent classification accuracy on 500+ symptom queries.
  * Reduced ML pipeline training time by 30% through end-to-end optimization.

### 📬 Connect

* 📧 [Pateldurgesh9340@gmail.com](mailto:Pateldurgesh9340@gmail.com)
* 📞 +91-9340715202
* 💼 [LinkedIn](https://linkedin.com/in/durgesh-patel-330523318)
* 🐙 [GitHub](https://github.com/DOPADON9340)

---

## 🎥 Demo

This project demonstrates how AI-powered Computer Vision can transform traditional retail stores into intelligent, data-driven environments that improve operational efficiency and customer experience.