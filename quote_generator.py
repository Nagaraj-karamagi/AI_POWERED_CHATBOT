import os
import streamlit as st
from groq import Groq

# ---------------- CONFIG ---------------- #

st.set_page_config(page_title="🔥 AI Quote Generator", page_icon="💬", layout="centered")

API_KEY = os.getenv("GROQ_API_KEY")

if not API_KEY:
    st.error("❌ GROQ_API_KEY not found in environment variables.")
    st.stop()

client = Groq(api_key=API_KEY)

# ---------------- UI ---------------- #

st.title("💬 AI Quote Generator")
st.caption("Instant motivational quotes using LLaMA 3.1 on Groq")

quote_type = st.selectbox(
    "Select quote type:",
    ["Motivational", "Inspirational", "Success", "Life", "Hard Work", "Confidence"]
)

topic = st.text_input("Enter topic (optional):", placeholder="career, exams, fitness, failure...")

# ---------------- GENERATE ---------------- #

if st.button("⚡ Generate Quote"):
    try:
        prompt = f"Give one short {quote_type.lower()} quote"
        if topic:
            prompt += f" about {topic}"
        prompt += ". Keep it powerful and positive."

        st.subheader("✨ Your Quote")
        output = st.empty()
        final_text = ""

        stream = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[{"role": "user", "content": prompt}],
            temperature=0.6,
            max_tokens=80,
            stream=True,
        )

        for chunk in stream:
            if chunk.choices[0].delta.content:
                final_text += chunk.choices[0].delta.content
                output.markdown(f"### 💡 {final_text}")

    except Exception as e:
        st.error(f"❌ Error: {e}")

# ---------------- CLEAR ---------------- #

if st.button("🧹 Clear"):
    st.rerun()
