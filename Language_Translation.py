import os
import streamlit as st
from groq import Groq

# ---------------- CONFIG ---------------- #

st.set_page_config(page_title="🌍 Smart AI Translator", page_icon="🌍", layout="centered")

API_KEY = os.getenv("GROQ_API_KEY")

if not API_KEY:
    st.error("❌ GROQ_API_KEY not found in environment variables.")
    st.stop()

client = Groq(api_key=API_KEY)

# ---------------- LANGUAGE LIST ---------------- #

languages = [
    "English", "Hindi", "Kannada", "Telugu", "Tamil", "Malayalam",
    "Bengali", "Marathi", "Gujarati", "Punjabi", "Urdu",
    "Spanish", "French", "German", "Chinese", "Japanese", "Arabic"
]

# ---------------- UI ---------------- #

st.title("🌍 Smart AI Language Translator")
st.caption("High-accuracy translation using LLaMA 3.1 (Groq)")

col1, col2 = st.columns(2)
with col1:
    source_lang = st.selectbox("From:", languages)
with col2:
    target_lang = st.selectbox("To:", languages)

tone = st.radio("Translation Style:", ["Formal Written", "Natural Spoken"])

input_text = st.text_area("✍ Enter text:", height=180)

# ---------------- TRANSLATE ---------------- #

if st.button("🚀 Translate"):
    if not input_text.strip():
        st.warning("Please enter text.")
    elif source_lang == target_lang:
        st.warning("Select different languages.")
    else:
        try:
            style_instruction = (
                "Use formal, grammatically correct written language."
                if tone == "Formal Written"
                else "Use natural, fluent spoken language."
            )

            prompt = f"""
You are a professional expert human translator.

Translate the following text from {source_lang} to {target_lang}.

Important Instructions:
- Preserve the exact meaning.
- Do NOT translate word-by-word.
- Use correct grammar.
- Use native-level fluency.
- Maintain natural sentence structure.
- {style_instruction}

If translating into Kannada:
- Use standard written Kannada grammar (ಶುದ್ಧ ಕನ್ನಡ ವ್ಯಾಕರಣ).
- Ensure correct sentence order.
- Avoid mixing English unless necessary.

Return ONLY the translated text.
Do not add explanations.

Text:
{input_text}
"""

            st.subheader("✅ Translation")
            output_box = st.empty()
            final_text = ""

            # 🔥 Use stronger model for better language quality
            stream = client.chat.completions.create(
                model="llama-3.3-70b-versatile",
                messages=[{"role": "user", "content": prompt}],
                temperature=0.1,
                max_tokens=600,
                stream=True,
            )

            for chunk in stream:
                if chunk.choices[0].delta.content:
                    final_text += chunk.choices[0].delta.content
                    output_box.markdown(final_text)

        except Exception as e:
            st.error(f"❌ Error: {e}")

# ---------------- CLEAR BUTTON ---------------- #

if st.button("🧹 Clear"):
    st.rerun()
