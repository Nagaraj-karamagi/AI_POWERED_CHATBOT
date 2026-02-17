import os
import streamlit as st
from groq import Groq
from pptx import Presentation
from pptx.util import Pt
from pptx.dml.color import RGBColor

# ---------------- CONFIG ---------------- #

st.set_page_config(page_title="AI Presentation Studio", page_icon="📊", layout="wide")

API_KEY = os.getenv("GROQ_API_KEY")
if not API_KEY:
    st.error("❌ GROQ_API_KEY not found in environment variables.")
    st.stop()

client = Groq(api_key=API_KEY)

# ---------------- THEMES ---------------- #

THEMES = {
    "Ocean Blue": RGBColor(210, 230, 255),
    "Purple Dream": RGBColor(235, 220, 255),
    "Mint Fresh": RGBColor(210, 255, 235),
    "Dark Pro": RGBColor(35, 35, 35),
}

TITLE_FONT = Pt(28)
CONTENT_FONT = Pt(16)

# ---------------- SESSION ---------------- #

if "slides" not in st.session_state:
    st.session_state.slides = []

if "index" not in st.session_state:
    st.session_state.index = 0

# ---------------- AI CONTENT ---------------- #

def generate_slides(topic, count):
    prompt = f"""
Create PowerPoint content for topic: {topic}

Give exactly {count} slides.

Format strictly:

Slide Title: ...
Points:
- ...
- ...
- ...

"""
    chat = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.4,
    )
    return chat.choices[0].message.content


def parse_slides(ai_text):
    blocks = ai_text.split("Slide Title:")
    slides = []

    for block in blocks:
        if block.strip():
            lines = block.strip().split("\n")
            title = lines[0].strip()
            points = [l.replace("-", "").strip() for l in lines if l.strip().startswith("-")]
            slides.append({"title": title, "points": points})

    return slides


# ---------------- PPT CREATOR ---------------- #

def create_ppt(topic, slides, theme):
    prs = Presentation()

    # Title slide
    s = prs.slides.add_slide(prs.slide_layouts[0])
    s.shapes.title.text = topic
    s.shapes.title.text_frame.paragraphs[0].font.size = Pt(36)

    for slide_data in slides:
        slide = prs.slides.add_slide(prs.slide_layouts[1])

        slide.background.fill.solid()
        slide.background.fill.fore_color.rgb = THEMES[theme]

        slide.shapes.title.text = slide_data["title"]
        slide.shapes.title.text_frame.paragraphs[0].font.size = TITLE_FONT

        tf = slide.placeholders[1].text_frame
        tf.clear()

        for p in slide_data["points"]:
            para = tf.add_paragraph()
            para.text = p
            para.font.size = CONTENT_FONT

    file_name = f"{topic.replace(' ','_')}_AI_Presentation.pptx"
    prs.save(file_name)
    return file_name


# ---------------- STUNNING UI ---------------- #

st.markdown("""
<style>
body { background: linear-gradient(120deg,#0f2027,#203a43,#2c5364); }
h1 { text-align:center; color:white; }
.card {
    background: rgba(255,255,255,0.08);
    backdrop-filter: blur(15px);
    border-radius: 20px;
    padding: 25px;
    box-shadow: 0 15px 40px rgba(0,0,0,0.5);
}
.slide-card{
    background: linear-gradient(135deg,#667eea,#764ba2);
    border-radius: 18px;
    padding: 25px;
    color: white;
    min-height: 320px;
}
.point{margin-left:10px;font-size:17px;}
button{border-radius:12px!important;}
</style>
""", unsafe_allow_html=True)

st.markdown("<h1>📊 AI Presentation Studio</h1>", unsafe_allow_html=True)

# ---------------- INPUT PANEL ---------------- #

left, right = st.columns([1,1.4])

with left:
    st.markdown("<div class='card'>", unsafe_allow_html=True)
    topic = st.text_input("🎯 Presentation Topic", placeholder="Artificial Intelligence in Healthcare")
    slide_count = st.slider("📄 Slides", 3, 12, 6)
    theme = st.selectbox("🎨 Theme", list(THEMES.keys()))
    generate = st.button("🚀 Create Slides", use_container_width=True)
    st.markdown("</div>", unsafe_allow_html=True)

# ---------------- GENERATE ---------------- #

if generate:
    with st.spinner("🤖 Designing slides..."):
        try:
            ai_text = generate_slides(topic, slide_count)
            slides = parse_slides(ai_text)
            st.session_state.slides = slides
            st.session_state.index = 0
        except Exception as e:
            st.error(e)

# ---------------- SLIDE PREVIEW ---------------- #

with right:
    if st.session_state.slides:
        slide = st.session_state.slides[st.session_state.index]

        st.markdown("<div class='slide-card'>", unsafe_allow_html=True)
        st.markdown(f"## {slide['title']}")
        for p in slide["points"]:
            st.markdown(f"<div class='point'>• {p}</div>", unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)

        colA, colB, colC = st.columns([1,2,1])

        with colA:
            if st.button("⬅ Previous"):
                if st.session_state.index > 0:
                    st.session_state.index -= 1

        with colC:
            if st.button("Next ➡"):
                if st.session_state.index < len(st.session_state.slides)-1:
                    st.session_state.index += 1

        if st.button("⬇ Download PPT", use_container_width=True):
            ppt_file = create_ppt(topic, st.session_state.slides, theme)
            with open(ppt_file,"rb") as f:
                st.download_button(
                    "📥 Download Presentation",
                    f,
                    file_name=ppt_file,
                    mime="application/vnd.openxmlformats-officedocument.presentationml.presentation",
                    use_container_width=True
                )
