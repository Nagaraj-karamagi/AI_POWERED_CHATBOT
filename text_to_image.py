import os
import requests
import streamlit as st
from PIL import Image
from io import BytesIO

# ---------------- PAGE CONFIG ---------------- #

st.set_page_config(
    page_title="AI Art Studio",
    page_icon="🎨",
    layout="wide"
)

# ---------------- CSS STYLING ---------------- #

st.markdown("""
<style>

body {
    background: linear-gradient(120deg, #0f2027, #203a43, #2c5364);
}

.main {
    padding: 0 !important;
}

.hero {
    text-align: center;
    padding: 40px 20px 10px;
}

.hero h1 {
    font-size: 3.2rem;
    font-weight: 800;
    background: linear-gradient(to right, #ff512f, #dd2476);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

.hero p {
    color: #cccccc;
    font-size: 1.1rem;
}

.glass-card {
    background: rgba(255,255,255,0.08);
    backdrop-filter: blur(12px);
    border-radius: 20px;
    padding: 25px;
    box-shadow: 0 10px 40px rgba(0,0,0,0.4);
}

.prompt-box textarea {
    background: rgba(255,255,255,0.12) !important;
    color: white !important;
    border-radius: 14px !important;
    border: none !important;
    font-size: 1rem;
}

.stButton button {
    background: linear-gradient(to right, #ff512f, #dd2476);
    color: white;
    border-radius: 14px;
    height: 48px;
    font-size: 1rem;
    border: none;
    transition: 0.3s;
}

.stButton button:hover {
    transform: scale(1.03);
    box-shadow: 0 8px 25px rgba(255,80,120,0.6);
}

.image-box img {
    border-radius: 18px;
    box-shadow: 0 15px 40px rgba(0,0,0,0.6);
}

.download-btn button {
    background: linear-gradient(to right, #00c6ff, #0072ff);
}

.footer {
    text-align: center;
    color: #aaa;
    padding: 20px;
    font-size: 0.9rem;
}

</style>
""", unsafe_allow_html=True)

# ---------------- API CONFIG ---------------- #

HF_API_KEY = os.getenv("HF_API_KEY")

if not HF_API_KEY:
    st.error("❌ HF_API_KEY not found in environment variables.")
    st.stop()

API_URL = "https://router.huggingface.co/hf-inference/models/stabilityai/stable-diffusion-xl-base-1.0"
HEADERS = {
    "Authorization": f"Bearer {HF_API_KEY}",
    "Content-Type": "application/json"
}

def generate_image(prompt):
    payload = {"inputs": prompt}
    r = requests.post(API_URL, headers=HEADERS, json=payload, timeout=120)
    if r.status_code != 200:
        raise Exception(r.text)
    return Image.open(BytesIO(r.content))

# ---------------- HERO ---------------- #

st.markdown("""
<div class="hero">
    <h1>🎨 AI Art Studio</h1>
    <p>Create stunning images from text using advanced AI</p>
</div>
""", unsafe_allow_html=True)

# ---------------- MAIN LAYOUT ---------------- #

col1, col2 = st.columns([1, 1.4], gap="large")

with col1:
    st.markdown('<div class="glass-card prompt-box">', unsafe_allow_html=True)
    st.markdown("### ✨ Describe Your Art")

    prompt = st.text_area(
        "",
        placeholder="A cyberpunk city with flying cars, neon lights, cinematic, 4k",
        height=140
    )

    generate = st.button("🚀 Generate Art", use_container_width=True)
    st.markdown('</div>', unsafe_allow_html=True)

with col2:
    st.markdown('<div class="glass-card image-box">', unsafe_allow_html=True)
    st.markdown("### 🖼 AI Generated Artwork")

    image_placeholder = st.empty()
    download_placeholder = st.empty()

    st.markdown('</div>', unsafe_allow_html=True)

# ---------------- GENERATION ---------------- #

if generate:
    if not prompt.strip():
        st.warning("Please describe the image.")
    else:
        with st.spinner("🎨 Painting your imagination..."):
            try:
                img = generate_image(prompt)
                image_placeholder.image(img, use_container_width=True)

                buf = BytesIO()
                img.save(buf, format="PNG")

                with st.container():
                    st.markdown('<div class="download-btn">', unsafe_allow_html=True)
                    download_placeholder.download_button(
                        "⬇ Download Artwork",
                        buf.getvalue(),
                        file_name="ai_art.png",
                        mime="image/png",
                        use_container_width=True
                    )
                    st.markdown('</div>', unsafe_allow_html=True)

            except Exception as e:
                st.error(f"❌ Error: {e}")

# ---------------- FOOTER ---------------- #

st.markdown("""
<div class="footer">
Built by Nagaraj • Powered by Stable Diffusion • AI Art Studio
</div>
""", unsafe_allow_html=True)
