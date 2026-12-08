# Crime Detection AI

A real-time video surveillance and anomaly detection web app. It watches a live camera feed, detects unusual or criminal activity using deep learning, captures snapshots, checks faces against a local criminal database, and sends SMS/email alerts through a web dashboard.

## What It Does

- **Live Video Monitoring:** Works with a local webcam, an RTSP CCTV stream, or a browser webcam streamed over WebSockets.
- **AI Anomaly Detection:** Uses a pre-trained **I3D** model to extract motion features from video clips and a custom **Transformer** model to classify activity as `Normal` or `Anomaly`.
- **Smart Incident Tracking:** Waits for 3 consecutive anomaly predictions before opening an incident (to cut down on false alarms), saves a snapshot image, and automatically marks the incident resolved once things return to normal.
- **Criminal Database & Face Matching:** Lets you add persons of interest with multiple photos. When an incident is confirmed, OpenCV checks the captured snapshot against saved photos and pops up an alert if there's a match.
- **Instant Alerts:** Sends SMS (via Twilio) and email (via SMTP) to the account owner and emergency contacts when an incident starts.
- **Web Dashboard:** Built with React and Firebase Google Sign-In, featuring live status cards, incident acknowledgement, and an incident history page.

## Tech Stack

- **AI / Vision:** PyTorch, Inception I3D, Custom Transformer (`CrimeTransformer`), OpenCV (Haar Cascades + ORB matching)
- **Backend:** FastAPI, Uvicorn, WebSockets, SQLAlchemy
- **Database:** SQLite (default for local dev) or PostgreSQL (via `DATABASE_URL`)
- **Frontend:** React, Vite, Tailwind CSS, React Router, Axios, Firebase Auth
- **Alerts & Deployment:** Twilio (SMS), SMTP (Email), Docker, Railway (backend), Vercel (frontend)

## Project Structure
Crime-Detection/
└── crime_detection/
    ├── backend/                  # FastAPI routes, AI pipeline, DB models, alert service
    ├── crime-detection-frontend/ # React + Vite dashboard
    ├── models/                   # Pre-trained I3D & Transformer weights
    ├── third_party/i3d/          # Inception I3D model code
    ├── data/                     # Local SQLite DB, snapshots, and criminal photos
    ├── Dockerfile
    └── Requirements.txt

## Getting Started Locally

### 1. Backend Setup

```bash
cd crime_detection
python -m venv venv
# Windows:
venv\Scripts\activate
# macOS / Linux:
# source venv/bin/activate

pip install -r Requirements.txt
```

Create a `.env` file inside `crime_detection/` (optional for local defaults; by default it uses SQLite and webcam `0`):

```env
CAMERA_SOURCE=0          # Use "0" for local webcam, "browser" for browser webcam, or an RTSP URL
PIPELINE_ENABLED=true
CORS_ORIGINS=http://localhost:5173
# DATABASE_URL=postgresql+psycopg2://USER:PASSWORD@HOST:5432/DATABASE
```

Start the backend server:

```bash
python -m backend.main
```

The API will be running at `http://localhost:8000` (health check at `/health`).

### 2. Frontend Setup

Open a new terminal:

```bash
cd crime_detection/crime-detection-frontend
npm install
npm run dev
```

Optionally create a `.env` file in `crime-detection-frontend/` if your backend is not on `http://localhost:8000`:

```env
VITE_API_URL=http://localhost:8000
```

Open the local Vite URL (usually `http://localhost:5173`), sign in with Google, complete the quick onboarding form, and head to the dashboard.

---

## Optional: SMS & Email Alerts

To enable notifications, add your Twilio and SMTP credentials to `crime_detection/.env`:

```env
TWILIO_ACCOUNT_SID=your_sid
TWILIO_AUTH_TOKEN=your_token
TWILIO_PHONE_NUMBER=+1234567890
TWILIO_DEFAULT_COUNTRY_CODE=+91

SMTP_HOST=smtp.gmail.com
SMTP_PORT=587
SMTP_USER=your_email@gmail.com
SMTP_PASSWORD=your_app_password
EMAIL_FROM=your_email@gmail.com

The built-in face matching uses lightweight OpenCV ORB feature matching and is meant as an assistive indicator only—always verify alerts manually before taking any real-world action.
```
