import streamlit as st
import PyPDF2
import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

st.set_page_config(page_title="AI Resume Analyzer", page_icon="📄", layout="centered")

st.markdown("""
    <style>
    .main { background-color: #f9f9f9; }
    .score-box {
        color: white;
        border-radius: 16px;
        padding: 24px;
        text-align: center;
        font-size: 48px;
        font-weight: bold;
        margin: 20px 0;
    }
    .section-title {
        font-size: 18px;
        font-weight: 700;
        color: #1F3864;
        margin-top: 20px;
    }
    </style>
""", unsafe_allow_html=True)

st.title("📄 AI Resume Analyzer")
st.markdown("Upload your resume and paste a job description to get an **AI-powered match score and feedback**.")

def extract_text_from_pdf(uploaded_file):
    reader = PyPDF2.PdfReader(uploaded_file)
    text = ""
    for page in reader.pages:
        text += page.extract_text() or ""
    return text.strip()

def analyze_resume(resume_text, job_description):
    prompt = f"""
You are a senior technical recruiter. Analyze the resume against the job description below.

RESUME:
{resume_text}

JOB DESCRIPTION:
{job_description}

Provide your response in the following exact format:

MATCH_SCORE: [a number from 0 to 100]

STRENGTHS:
- [strength 1]
- [strength 2]
- [strength 3]

GAPS:
- [gap 1]
- [gap 2]
- [gap 3]

MISSING_KEYWORDS:
- [keyword 1]
- [keyword 2]
- [keyword 3]

RECOMMENDATIONS:
- [recommendation 1]
- [recommendation 2]
- [recommendation 3]

SUMMARY:
[2-3 sentence overall summary of fit]
"""
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.4,
    )
    return response.choices[0].message.content

def parse_section(text, section_name):
    lines = text.split("\n")
    capturing = False
    items = []
    for line in lines:
        if line.strip().startswith(section_name):
            capturing = True
            continue
        if capturing:
            if line.strip().startswith("-"):
                items.append(line.strip().lstrip("- ").strip())
            elif line.strip() == "":
                continue
            elif any(line.strip().startswith(h) for h in ["STRENGTHS","GAPS","MISSING","RECOMMENDATIONS","SUMMARY","MATCH"]):
                break
    return items

def parse_score(text):
    for line in text.split("\n"):
        if "MATCH_SCORE:" in line:
            try:
                return int(line.split(":")[1].strip())
            except:
                return None
    return None

def parse_summary(text):
    lines = text.split("\n")
    capturing = False
    summary = []
    for line in lines:
        if line.strip().startswith("SUMMARY:"):
            capturing = True
            inline = line.replace("SUMMARY:", "").strip()
            if inline:
                summary.append(inline)
            continue
        if capturing:
            if line.strip():
                summary.append(line.strip())
    return " ".join(summary)

col1, col2 = st.columns(2)

with col1:
    st.markdown("### 📎 Upload Resume (PDF)")
    uploaded_file = st.file_uploader("Upload PDF", type=["pdf"], label_visibility="collapsed")

with col2:
    st.markdown("### 📋 Paste Job Description")
    job_desc = st.text_area("Job Description", height=200, placeholder="Paste the full job description here...", label_visibility="collapsed")

analyze_btn = st.button("🔍 Analyze Resume", use_container_width=True, type="primary")

if analyze_btn:
    if not uploaded_file:
        st.warning("Please upload a resume PDF.")
    elif not job_desc.strip():
        st.warning("Please paste a job description.")
    else:
        with st.spinner("Analyzing your resume with AI... ⏳"):
            resume_text = extract_text_from_pdf(uploaded_file)
            if not resume_text:
                st.error("Could not extract text from PDF. Please ensure it is not a scanned image.")
            else:
                result = analyze_resume(resume_text, job_desc)
                score = parse_score(result)
                strengths = parse_section(result, "STRENGTHS")
                gaps = parse_section(result, "GAPS")
                keywords = parse_section(result, "MISSING_KEYWORDS")
                recommendations = parse_section(result, "RECOMMENDATIONS")
                summary = parse_summary(result)

                st.markdown("---")
                if score is not None:
                    color = "#27ae60" if score >= 70 else "#e67e22" if score >= 50 else "#e74c3c"
                    st.markdown(f'<div class="score-box" style="background: linear-gradient(135deg, {color}, #1F3864);">Match Score: {score}/100</div>', unsafe_allow_html=True)

                if summary:
                    st.markdown('<div class="section-title">📝 Overall Summary</div>', unsafe_allow_html=True)
                    st.info(summary)

                c1, c2, c3 = st.columns(3)
                with c1:
                    st.markdown('<div class="section-title">✅ Strengths</div>', unsafe_allow_html=True)
                    for s in strengths:
                        st.success(f"• {s}")
                with c2:
                    st.markdown('<div class="section-title">⚠️ Gaps</div>', unsafe_allow_html=True)
                    for g in gaps:
                        st.warning(f"• {g}")
                with c3:
                    st.markdown('<div class="section-title">🔑 Missing Keywords</div>', unsafe_allow_html=True)
                    for k in keywords:
                        st.error(f"• {k}")

                st.markdown('<div class="section-title">💡 Recommendations</div>', unsafe_allow_html=True)
                for i, r in enumerate(recommendations, 1):
                    st.markdown(f"**{i}.** {r}")

                with st.expander("🔎 View Raw AI Output"):
                    st.text(result)