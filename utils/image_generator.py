
import os
import base64
import requests
import streamlit as st

from pathlib import Path
from dotenv import load_dotenv

load_dotenv()


def get_secret(key):
    """Read credentials locally or from Streamlit Cloud Secrets."""

    value = os.getenv(key)

    if value:
        return value

    try:
        return st.secrets.get(key)
    except Exception:
        return None


ACCOUNT_ID = get_secret("CLOUDFLARE_ACCOUNT_ID")
API_TOKEN = get_secret("CLOUDFLARE_API_TOKEN")

MODEL_ID = "@cf/black-forest-labs/flux-1-schnell"

API_URL = (
    f"https://api.cloudflare.com/client/v4/accounts/"
    f"{ACCOUNT_ID}/ai/run/{MODEL_ID}"
)


def generate_image(prompt, output_path="generated_images/output.jpg"):

    if not ACCOUNT_ID or not API_TOKEN:
        raise ValueError(
            "Cloudflare credentials missing. Configure .env "
            "locally or Streamlit Cloud Secrets."
        )

    if not prompt or not prompt.strip():
        raise ValueError("Please provide an image prompt.")

    headers = {
        "Authorization": f"Bearer {API_TOKEN}",
        "Content-Type": "application/json"
    }

    payload = {
        "prompt": prompt.strip(),
        "steps": 4
    }

    response = requests.post(
        API_URL,
        headers=headers,
        json=payload,
        timeout=180
    )

    if response.status_code != 200:
        raise RuntimeError(
            f"Cloudflare API error ({response.status_code}): "
            f"{response.text[:1000]}"
        )

    data = response.json()

    if not data.get("success"):
        raise RuntimeError(
            f"Image generation failed: {data.get('errors')}"
        )

    image_base64 = data.get("result", {}).get("image")

    if not image_base64:
        raise RuntimeError("No image data received from Cloudflare.")

    image_bytes = base64.b64decode(image_base64)

    output = Path(output_path)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_bytes(image_bytes)

    return str(output.resolve())
