import os
import streamlit as st
from groq import Groq
from datetime import datetime

st.set_page_config(page_title="AI Chatbot", page_icon="🤖", layout="centered")

API_KEY = os.getenv("GROQ_API_KEY")

if not API_KEY:
    st.error("❌ GROQ_API_KEY not found in environment variables.")
    st.stop()

client = Groq(api_key=API_KEY)

# ✅ Get today's real date
today = datetime.now().strftime("%B %d, %Y")

if "messages" not in st.session_state:
    st.session_state.messages = []

st.title("🤖 AI Chatbot (LLaMA 3.1)")
st.caption("Powered by Groq API")

for role, msg in st.session_state.messages:
    with st.chat_message(role):
        st.markdown(msg)

prompt = st.chat_input("Type your message...")

if prompt:
    st.session_state.messages.append(("user", prompt))
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            try:
                chat = client.chat.completions.create(
                    model="llama-3.1-8b-instant",
                    messages=[
                        {
                            "role": "system",
                            "content": f"You are a helpful assistant. Today's date is {today}. Use this when answering date-related questions."
                        },
                        *[
                            {"role": r, "content": m}
                            for r, m in st.session_state.messages
                        ],
                    ],
                )
                reply = chat.choices[0].message.content
            except Exception as e:
                reply = f"❌ Error: {e}"

        st.markdown(reply)

    st.session_state.messages.append(("assistant", reply))

if st.button("🧹 Clear Chat"):
    st.session_state.messages = []
    st.rerun()