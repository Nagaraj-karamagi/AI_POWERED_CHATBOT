import os
import streamlit as st
from groq import Groq
from PIL import Image
from io import BytesIO
import requests

# ---------------- CONFIG ---------------- #

st.set_page_config(page_title="📱 Social Media Post Generator", layout="centered")

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
HF_API_KEY = os.getenv("HF_API_KEY")

if not GROQ_API_KEY or not HF_API_KEY:
    st.error("❌ API keys not found. Set GROQ_API_KEY and HF_API_KEY.")
    st.stop()

groq_client = Groq(api_key=GROQ_API_KEY)

HF_IMAGE_URL = "https://api-inference.huggingface.co/models/stabilityai/stable-diffusion-xl-base-1.0"
HF_HEADERS = {"Authorization": f"Bearer {HF_API_KEY}"}

# ---------------- FUNCTIONS ---------------- #

def generate_caption(prompt):
    try:
        response = groq_client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[
                {"role": "system", "content": "You are a professional social media content creator."},
                {"role": "user", "content": f"""
Create an engaging, catchy social media caption for this idea:

{prompt}

Keep it short, engaging, and include emojis.
"""}
            ],
            temperature=0.7,
        )

        return response.choices[0].message.content

    except Exception as e:
        st.error(f"Caption Error: {e}")
        return None


def generate_image(prompt):
    try:
        payload = {
            "inputs": prompt,
            "options": {"wait_for_model": True}
        }

        response = requests.post(
            HF_IMAGE_URL,
            headers=HF_HEADERS,
            json=payload,
            timeout=180
        )

        if response.status_code != 200:
            raise Exception(response.text)

        return Image.open(BytesIO(response.content))

    except Exception as e:
        st.error(f"Image Error: {e}")
        return None


# ---------------- UI ---------------- #

st.title("📱 AI Social Media Post Generator")

prompt = st.text_input("Enter your post idea:")

if st.button("🚀 Generate Post"):
    if not prompt.strip():
        st.warning("Please enter a prompt.")
    else:
        with st.spinner("Generating content..."):
            image = generate_image(prompt)
            caption = generate_caption(prompt)

            if image:
                st.image(image, use_container_width=True)

            if caption:
                st.subheader("📝 Caption")
                st.write(caption)

                st.download_button(
                    "⬇ Download Caption",
                    caption,
                    file_name="caption.txt"
                )

            if image:
                img_buffer = BytesIO()
                image.save(img_buffer, format="PNG")

                st.download_button(
                    "⬇ Download Image",
                    img_buffer.getvalue(),
                    file_name="social_media_image.png",
                    mime="image/png"
                )
