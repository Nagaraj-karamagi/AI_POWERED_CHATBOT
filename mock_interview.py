import streamlit as st
import os
from groq import Groq

# ---------------- CONFIG ---------------- #

st.set_page_config(page_title="AI Mock Interview", page_icon="🎤", layout="wide")

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

if not GROQ_API_KEY:
    st.error("❌ GROQ_API_KEY not found in environment variables.")
    st.stop()

client = Groq(api_key=GROQ_API_KEY)

# ---------------- SESSION STATE ---------------- #

if "question" not in st.session_state:
    st.session_state.question = None

if "feedback" not in st.session_state:
    st.session_state.feedback = None

# ---------------- UI ---------------- #

st.title("🎤 AI Mock Interview Simulator (Powered by Groq)")

col1, col2 = st.columns(2)

with col1:
    role = st.selectbox(
        "Select Role",
        ["Frontend Developer", "Backend Developer", "Full Stack Developer"]
    )

    difficulty = st.selectbox(
        "Select Difficulty",
        ["Easy", "Medium", "Hard"]
    )

    generate_btn = st.button("Generate Question")

# ---------------- GENERATE QUESTION ---------------- #

if generate_btn:
    with st.spinner("Generating interview question..."):
        try:
            chat = client.chat.completions.create(
                model="llama-3.1-8b-instant",
                messages=[
                    {"role": "system", "content": "You are a professional technical interviewer."},
                    {"role": "user", "content": f"Generate one {difficulty} level interview question for a {role}."}
                ],
                temperature=0.6,
            )

            st.session_state.question = chat.choices[0].message.content
            st.session_state.feedback = None

        except Exception as e:
            st.error(f"❌ Error: {e}")

# ---------------- SHOW QUESTION ---------------- #

if st.session_state.question:
    st.subheader("📝 Interview Question")
    st.write(st.session_state.question)

    user_answer = st.text_area("Your Answer", height=200)

    submit_btn = st.button("Submit Answer")

    if submit_btn:
        if not user_answer.strip():
            st.warning("Please write your answer before submitting.")
        else:
            with st.spinner("Evaluating your answer..."):
                try:
                    evaluation = client.chat.completions.create(
                        model="llama-3.1-8b-instant",
                        messages=[
                            {
                                "role": "system",
                                "content": "You are a strict technical interviewer. Evaluate answers and give score out of 10 with improvement suggestions."
                            },
                            {
                                "role": "user",
                                "content": f"""
                                Question: {st.session_state.question}
                                Candidate Answer: {user_answer}

                                Provide:
                                1. Score out of 10
                                2. Strengths
                                3. Weaknesses
                                4. Improved sample answer
                                """
                            }
                        ],
                        temperature=0.3,
                    )

                    st.session_state.feedback = evaluation.choices[0].message.content

                except Exception as e:
                    st.error(f"❌ Error: {e}")

# ---------------- SHOW FEEDBACK ---------------- #

if st.session_state.feedback:
    st.subheader("📊 Evaluation Feedback")
    st.write(st.session_state.feedback)
