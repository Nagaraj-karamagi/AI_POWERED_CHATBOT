from flask import Flask, render_template_string, jsonify, request
import subprocess
import os

app = Flask(__name__)

TOOLS_DIRECTORY = r"D:\AI_CHATBOT"

TOOLS = {
    "mock_interview": ["mock_interview.py", "https://img.icons8.com/color/200/microphone.png", "Practice AI-powered technical interviews."],
    "text_to_ppt": ["text_to_ppt.py", "https://img.icons8.com/clouds/200/000000/ms-powerpoint.png", "Convert text into PowerPoint slides."],
    "blog_creator": ["blog_creator.py", "https://img.icons8.com/color/200/000000/blog.png", "Generate high-quality AI blogs instantly."],
    "chatbot": ["chatbot.py", "https://img.icons8.com/color/200/000000/chat.png", "Smart AI chatbot assistant."],
    "email_generator": ["email_generator.py", "https://img.icons8.com/fluency/200/000000/new-post.png", "Generate professional emails."],
    "language_translation": ["Language_Translation.py", "https://img.icons8.com/color/200/000000/translate.png", "Translate text across languages."],
    "resume_creator": ["resume_creator.py", "https://img.icons8.com/color/200/000000/resume.png", "Build AI-powered resumes."],
    "social_media_post_generator": ["social_media_post_generator.py", "https://img.icons8.com/color/200/000000/facebook-like.png", "Create viral social posts."],
    "text_to_image": ["text_to_image.py", "https://img.icons8.com/dusk/200/000000/picture.png", "Generate AI images from text."]
}

html_template = """
<!DOCTYPE html>
<html>
<head>
<title>AI Powered Suite</title>
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<style>
*{margin:0;padding:0;box-sizing:border-box;font-family:'Inter',sans-serif}

body{
    background: radial-gradient(circle at top,#0f2027,#203a43,#2c5364);
    color:white;
    overflow-x:hidden;
}

/* NAVBAR */
nav{
    display:flex;
    justify-content:space-between;
    padding:20px 8%;
    align-items:center;
}
nav h2{
    font-weight:700;
    background:linear-gradient(to right,#00c6ff,#ff00cc);
    -webkit-background-clip:text;
    -webkit-text-fill-color:transparent;
}
nav button{
    background:#ff512f;
    border:none;
    padding:8px 16px;
    border-radius:20px;
    cursor:pointer;
}

/* HERO */
.hero{
    text-align:center;
    padding:80px 20px 40px;
}
.hero h1{
    font-size:3.5rem;
    font-weight:800;
    background:linear-gradient(to right,#00c6ff,#ff00cc);
    -webkit-background-clip:text;
    -webkit-text-fill-color:transparent;
}
.hero p{
    color:#ccc;
    margin-top:15px;
    font-size:1.2rem;
}

/* SEARCH */
.search{
    text-align:center;
    margin:30px;
}
.search input{
    width:60%;
    padding:12px 20px;
    border-radius:30px;
    border:none;
    outline:none;
    font-size:1rem;
}

/* GRID */
.grid{
    display:grid;
    grid-template-columns:repeat(auto-fit,minmax(260px,1fr));
    gap:30px;
    padding:40px 8%;
}

/* CARD */
.card{
    background:rgba(255,255,255,0.08);
    backdrop-filter:blur(20px);
    border-radius:25px;
    padding:30px;
    text-align:center;
    transition:all 0.4s ease;
    box-shadow:0 20px 60px rgba(0,0,0,0.4);
}

.card:hover{
    transform:translateY(-15px) scale(1.05);
    box-shadow:0 30px 80px rgba(0,0,0,0.6);
}

.card img{
    width:90px;
    margin-bottom:15px;
}

.card h3{
    margin-bottom:10px;
}

.card p{
    font-size:0.9rem;
    color:#ddd;
    margin-bottom:20px;
}

.launch-btn{
    background:linear-gradient(to right,#ff512f,#dd2476);
    border:none;
    padding:10px 20px;
    border-radius:25px;
    cursor:pointer;
    color:white;
    transition:0.3s;
}
.launch-btn:hover{
    transform:scale(1.1);
}

/* FOOTER */
footer{
    text-align:center;
    padding:40px 20px;
    color:#aaa;
}

/* LOADER */
.loading{
    position:fixed;
    inset:0;
    background:rgba(0,0,0,0.6);
    display:none;
    justify-content:center;
    align-items:center;
    z-index:1000;
}
.loading div{
    background:white;
    color:black;
    padding:20px 40px;
    border-radius:10px;
    font-weight:bold;
}
</style>
</head>

<body>

<nav>
    <h2>AI Powered Suite</h2>
</nav>

<section class="hero">
    <h1>🚀 AI Productivity Hub</h1>
    <p>All-in-one intelligent tools to boost your workflow</p>
</section>

<div class="search">
    <input type="text" id="searchBox" placeholder="Search tools..." onkeyup="filterTools()">
</div>

<div class="grid" id="toolGrid">
{% for tool, data in tools.items() %}
<div class="card">
    <img src="{{ data[1] }}">
    <h3>{{ tool.replace('_',' ').title() }}</h3>
    <p>{{ data[2] }}</p>
    <button class="launch-btn" onclick="runTool('{{ tool }}')">Launch</button>
</div>
{% endfor %}
</div>

<footer>
    © 2026 AI Powered Chatbot • Built by Nagaraj
</footer>

<div class="loading" id="loader">
    <div>Launching Tool... 🚀</div>
</div>

<script>
function runTool(name){
    document.getElementById("loader").style.display="flex";
    fetch("/run-tool",{
        method:"POST",
        headers:{"Content-Type":"application/json"},
        body:JSON.stringify({tool:name})
    })
    .then(r=>r.json())
    .then(d=>{
        document.getElementById("loader").style.display="none";
        alert(d.message);
    })
    .catch(e=>{
        document.getElementById("loader").style.display="none";
        alert("Error: "+e);
    });
}

function filterTools(){
    let input=document.getElementById("searchBox").value.toLowerCase();
    let cards=document.getElementsByClassName("card");
    for(let i=0;i<cards.length;i++){
        let text=cards[i].innerText.toLowerCase();
        cards[i].style.display=text.includes(input)?"block":"none";
    }
}
</script>

</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(html_template, tools=TOOLS)

@app.route("/run-tool", methods=["POST"])
def run_tool():
    data = request.get_json()
    tool = data.get("tool")

    if tool not in TOOLS:
        return jsonify({"message": "Invalid tool"}), 400

    script_path = os.path.join(TOOLS_DIRECTORY, TOOLS[tool][0])

    if not os.path.exists(script_path):
        return jsonify({"message": f"File not found: {script_path}"}), 404

    try:
        subprocess.Popen(["python", "-m", "streamlit", "run", script_path])
        return jsonify({"message": f"{tool.replace('_',' ').title()} launched successfully!"})
    except Exception as e:
        return jsonify({"message": str(e)}), 500

if __name__ == "__main__":
    app.run(port=5000, debug=True)
