"""Free Hugging Face Gradio Space entry point for the existing FastAPI API."""

import os

import gradio as gr
import uvicorn

from backend.api import app as api_app


with gr.Blocks(title="Crime Detection API") as demo:
    gr.Markdown(
        "# Crime Detection API\n\n"
        "The backend is running. Use `/health` to verify it, or connect the "
        "Vercel dashboard using this Space's URL."
    )


# The small Gradio page satisfies the free Space runtime while all original
# FastAPI routes, static files, and WebSocket endpoints stay on the same app.
app = gr.mount_gradio_app(api_app, demo, path="/ui")


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=int(os.getenv("PORT", "7860")))
