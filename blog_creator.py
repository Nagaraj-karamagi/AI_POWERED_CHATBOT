import streamlit as st
import os
from groq import Groq

# ---------------- CONFIG ---------------- #

st.set_page_config(page_title="AI Blog Creator", page_icon="📝", layout="wide")

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

if not GROQ_API_KEY:
    st.error("❌ GROQ_API_KEY not found in environment variables.")
    st.stop()

client = Groq(api_key=GROQ_API_KEY)

# ---------------- FUNCTION ---------------- #

def generate_blog(topic):
    try:
        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[
                {
                    "role": "system",
                    "content": "You are a professional blog writer."
                },
                {
                    "role": "user",
                    "content": f"""
                    Write a detailed, engaging blog post about: {topic}

                    Structure:
                    1. Catchy Title
                    2. Introduction
                    3. Main Content with headings
                    4. Conclusion
                    """
                }
            ],
            temperature=0.7,
        )

        return response.choices[0].message.content

    except Exception as e:
        st.error(f"Error: {e}")
        return None

# ---------------- UI ---------------- #

st.title("📝 AI Blog Creator (Powered by Groq)")

topic = st.text_input("Enter Blog Topic")

generate_btn = st.button("Generate Blog")

if generate_btn:
    if not topic.strip():
        st.warning("Please enter a topic.")
    else:
        with st.spinner("Generating blog..."):
            blog_content = generate_blog(topic)

            if blog_content:
                st.subheader("📄 Generated Blog")
                st.write(blog_content)

                st.download_button(
                    "⬇ Download Blog",
                    blog_content,
                    file_name="generated_blog.txt",
                    mime="text/plain",
                    use_container_width=True
                )
