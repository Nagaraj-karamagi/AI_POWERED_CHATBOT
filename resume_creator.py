import os
import streamlit as st
from groq import Groq
from fpdf import FPDF

# ---------------- CONFIG ---------------- #

st.set_page_config(page_title="AI Resume Builder", page_icon="📄", layout="centered")

API_KEY = os.getenv("GROQ_API_KEY")

if not API_KEY:
    st.error("❌ GROQ_API_KEY not found in environment variables.")
    st.stop()

client = Groq(api_key=API_KEY)

# ---------------- SESSION ---------------- #

if "data" not in st.session_state:
    st.session_state.data = {}

# ---------------- PDF CREATOR ---------------- #

def create_pdf(d):
    pdf = FPDF()
    pdf.set_auto_page_break(auto=True, margin=12)
    pdf.add_page()

    pdf.set_font("Arial", "B", 16)
    pdf.cell(0, 10, d["name"], ln=True)
    pdf.set_font("Arial", size=11)
    pdf.cell(0, 8, f"{d['email']} | {d['phone']} | {d['location']}", ln=True)

    def section(title, text):
        pdf.ln(4)
        pdf.set_font("Arial", "B", 13)
        pdf.cell(0, 8, title, ln=True)
        pdf.set_font("Arial", size=11)
        pdf.multi_cell(0, 7, text)

    section("Career Objective", d["objective"])
    section("Skills", d["skills"])
    section("Projects", d["projects"])
    section("Work Experience", d["experience"])
    section("Education", d["education"])
    section("Certifications", d["certifications"])

    file_name = "AI_Resume.pdf"
    pdf.output(file_name)
    return file_name

# ---------------- UI ---------------- #

st.title("📄 AI Resume Builder")
st.caption("Build professional resume using AI")

with st.form("resume_form"):
    st.subheader("Personal Info")
    name = st.text_input("Full Name")
    email = st.text_input("Email")
    phone = st.text_input("Phone")
    location = st.text_input("Location")

    st.subheader("Career Objective")
    objective_input = st.text_area("Short career goal")

    st.subheader("Skills")
    skills_input = st.text_area("Comma separated skills")

    st.subheader("Projects")
    projects_input = st.text_area("Describe your projects")

    st.subheader("Work Experience (if any)")
    experience_input = st.text_area("Job / Internship experience")

    st.subheader("Education")
    education_input = st.text_area("Degree, college, year")

    st.subheader("Certifications / Achievements")
    cert_input = st.text_area("Courses, certifications, awards")

    submit = st.form_submit_button("✨ Enhance & Generate Resume")

# ---------------- AI ENHANCEMENT ---------------- #

if submit:
    if not name or not skills_input or not education_input:
        st.warning("Please fill at least Name, Skills and Education.")
    else:
        with st.spinner("Enhancing resume with AI..."):
            try:
                prompt = f"""
Improve and professionally rewrite the following resume details:

Objective: {objective_input}
Skills: {skills_input}
Projects: {projects_input}
Experience: {experience_input}
Education: {education_input}
Certifications: {cert_input}

Make bullet-style professional content.
"""

                chat = client.chat.completions.create(
                    model="llama-3.1-8b-instant",
                    messages=[
                        {"role": "system", "content": "You are an expert resume writer."},
                        {"role": "user", "content": prompt},
                    ],
                )

                enhanced = chat.choices[0].message.content

                st.success("✅ Resume content enhanced!")

                st.subheader("📌 Enhanced Resume Content")
                st.text_area("Preview", enhanced, height=300)

                st.session_state.data = {
                    "name": name,
                    "email": email,
                    "phone": phone,
                    "location": location,
                    "objective": objective_input or "Fresher seeking opportunity to grow in software field.",
                    "skills": skills_input,
                    "projects": projects_input,
                    "experience": experience_input or "Fresher",
                    "education": education_input,
                    "certifications": cert_input or "N/A",
                }

            except Exception as e:
                st.error(f"❌ Error: {e}")

# ---------------- PDF DOWNLOAD ---------------- #

if st.session_state.data:
    if st.button("📥 Download Resume PDF"):
        file = create_pdf(st.session_state.data)
        with open(file, "rb") as f:
            st.download_button("Download Resume", f, file_name="Resume.pdf", mime="application/pdf")
