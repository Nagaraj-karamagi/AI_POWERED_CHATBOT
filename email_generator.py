import os
import streamlit as st
from groq import Groq

# ---------------- CONFIG ---------------- #

st.set_page_config(page_title="AI Email Generator", page_icon="📧", layout="centered")

API_KEY = os.getenv("GROQ_API_KEY")

if not API_KEY:
    st.error("❌ GROQ_API_KEY not found in environment variables.")
    st.stop()

client = Groq(api_key=API_KEY)

# ---------------- UI ---------------- #

st.title("📧 AI Email Generator")
st.caption("Generate professional emails using AI")

reason = st.selectbox(
    "Select email type:",
    [
        "Job Application",
        "Follow-up Email",
        "Request for Information",
        "Thank You Email",
        "Complaint Email",
        "General Inquiry",
    ],
)

recipient = st.text_input("Recipient (optional):")
details = st.text_area("Enter details / context for the email:", height=180)
subject = st.text_input("Subject (optional):")

if st.button("✍ Generate Email"):
    if not details:
        st.warning("Please enter email details.")
    else:
        with st.spinner("Generating email..."):
            try:
                prompt = f"""
Write a professional {reason}.
Recipient: {recipient if recipient else "Not specified"}
Subject: {subject if subject else "Not specified"}

Context:
{details}

Write in polite, professional tone.
"""

                chat = client.chat.completions.create(
                    model="llama-3.1-8b-instant",
                    messages=[
                        {"role": "system", "content": "You are a professional email writing assistant."},
                        {"role": "user", "content": prompt},
                    ],
                )

                email_text = chat.choices[0].message.content

                st.subheader("✅ Generated Email")
                st.text_area("Email Content:", email_text, height=300)

            except Exception as e:
                st.error(f"❌ Error: {e}")
