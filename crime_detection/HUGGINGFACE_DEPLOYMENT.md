# Deploy to Hugging Face Spaces and Vercel

This project is split into two deployments:

- **Frontend:** Vercel (`crime-detection-frontend`)
- **API/model backend:** Hugging Face Gradio Space (this folder)

## Important persistence note

Hugging Face's free Space disk is temporary. SQLite data, uploaded criminal
photos, and snapshots can disappear whenever the Space restarts or sleeps.
For a portfolio/demo deployment, this is acceptable. For retained users,
photos, incidents, and alerts, configure a hosted PostgreSQL database through
`DATABASE_URL` and move uploaded files to object storage before treating the
application as production-ready.

## 1. Create the Hugging Face backend Space

1. Create an account at https://huggingface.co if needed.
2. Click **New Space**.
3. Choose a name such as `crime-detection-api`, select **Gradio**, choose the
   **Blank** template, and select
   **Public** (or Private if you have the required plan and will configure
   access accordingly).
4. Keep the default free **CPU Basic** hardware.
5. Clone/download the new Space repository and copy the *contents* of this
   `crime_detection` folder into its root. The Space repository root must
   contain `app.py`, `Requirements.txt`, `packages.txt`, `backend/`, `models/`,
   `third_party/`, and this `README.md`. `Dockerfile` is not used by the free
   Gradio Space and does not need to be uploaded.
6. Commit and push the files. Hugging Face installs the Python dependencies
   automatically. The first build can take several minutes because PyTorch is
   installed.

Do not upload `venv/`, `.env`, `data/`, `snapshots/`, `criminal_photos/`, or
`crime_detection.db`.

### Configure Space variables

Open **Settings → Variables and secrets** in the Space. Add these variables:

| Variable | Initial value |
| --- | --- |
| `CORS_ORIGINS` | `*` temporarily; replace with the Vercel URL in step 3 |
| `PUBLIC_API_URL` | `https://YOUR-SPACE.hf.space` |
| `PIPELINE_ENABLED` | `false` |
| `CAMERA_SOURCE` | `disabled` |
| `DATA_DIR` | `/tmp/crime_detection` |

Use **Secrets**, not Variables, for `DATABASE_URL`, Twilio credentials, SMTP
passwords, or any private value.

When the build says **Running**, visit:

`https://YOUR-SPACE.hf.space/health`

It must show `{"status":"healthy"}`. Copy the Space URL without a trailing
slash; it is the value used by Vercel.

## 2. Deploy the Vercel frontend

1. Push the project to GitHub if it is not already there.
2. In Vercel, click **Add New → Project** and import that GitHub repository.
3. Set **Root Directory** to `crime_detection/crime-detection-frontend`.
4. Vercel detects Vite automatically. Leave the build command as `npm run build`
   and the output directory as `dist`.
5. Under **Environment Variables**, add this for Production and Preview:

   ```text
   VITE_API_URL=https://YOUR-SPACE.hf.space
   ```

6. Deploy. Copy the resulting production URL, for example
   `https://crime-detection-frontend.vercel.app`.

## 3. Lock the backend to your frontend

1. Return to the Hugging Face Space → **Settings → Variables and secrets**.
2. Change `CORS_ORIGINS` from `*` to the exact Vercel production URL:

   ```text
   https://crime-detection-frontend.vercel.app
   ```

   To permit local development as well, use a comma-separated value:

   ```text
   http://localhost:5173,https://crime-detection-frontend.vercel.app
   ```

3. Restart the Space (or make a small commit) for the environment change to
   apply.
4. Open the Vercel URL, sign in, and verify that dashboard requests work.

## Optional: enable webcam inference

The cloud container cannot access your laptop's camera directly. This project
can instead receive browser webcam frames over a WebSocket.

1. In the Space variables set `CAMERA_SOURCE=browser` and
   `PIPELINE_ENABLED=true`.
2. Restart the Space.
3. Select the webcam source in the dashboard, allow browser camera permission,
   and keep that browser tab open while detection runs.

For a public network camera instead, set `CAMERA_SOURCE` to its publicly
reachable RTSP URL and keep `PIPELINE_ENABLED=true`. Never put credentials in
the RTSP URL as a public Variable; use a Secret if credentials are needed.

## Free-tier behaviour

CPU Basic has no GPU and Spaces sleep when inactive. The first request after
sleep can take time while the container and model start. It is suitable for a
demo, not continuous real-time monitoring. Do not enable the camera pipeline
unless actively demonstrating it.
