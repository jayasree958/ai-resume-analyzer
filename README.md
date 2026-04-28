# 📄 AI Resume Analyzer

An AI-powered web application that analyzes your resume against a job description and provides a **match score, strengths, gaps, missing keywords, and actionable recommendations** — built with OpenAI GPT-4 and Streamlit.

---

## 🚀 Demo

> Upload your resume PDF → Paste a Job Description → Get instant AI feedback!

![AI Resume Analyzer Screenshot](screenshot.png)

---

## ✨ Features

- 📎 **PDF Resume Upload** — Extracts text automatically from any resume PDF
- 🧠 **GPT-4 Powered Analysis** — Deep semantic understanding of resume vs JD fit
- 📊 **Match Score (0–100)** — Color-coded score (green / orange / red)
- ✅ **Strengths** — What you're doing right
- ⚠️ **Gaps** — Skills or experience missing from your resume
- 🔑 **Missing Keywords** — ATS keywords not present in your resume
- 💡 **Recommendations** — Specific actions to improve your resume for this role

---

## 🛠️ Tech Stack

| Layer | Technology |
|-------|-----------|
| Frontend | Streamlit |
| AI / LLM | OpenAI GPT-4 API |
| PDF Parsing | PyPDF2 |
| Config | python-dotenv |
| Version Control | Git + GitHub |

---

## ⚙️ Setup & Installation

### 1. Clone the repository
```bash
git clone https://github.com/YOUR_USERNAME/ai-resume-analyzer.git
cd ai-resume-analyzer
```

### 2. Create a virtual environment
```bash
python -m venv venv
source venv/bin/activate        # Mac/Linux
venv\Scripts\activate           # Windows
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Add your OpenAI API Key
```bash
cp .env.example .env
```
Open `.env` and replace with your actual key:
```
OPENAI_API_KEY=sk-xxxxxxxxxxxxxxxx
```

### 5. Run the app
```bash
streamlit run app.py
```

Open your browser at **http://localhost:8501**

---

## 📁 Project Structure

```
ai-resume-analyzer/
│
├── app.py                  # Main Streamlit application
├── requirements.txt        # Python dependencies
├── .env.example            # Environment variable template
├── .gitignore              # Git ignore rules (keeps .env safe)
└── README.md               # Project documentation
```

---

## 🔐 Security Note

Your API key is stored in a `.env` file which is listed in `.gitignore` — it will **never** be pushed to GitHub.

---

## 🧠 How It Works

1. User uploads a PDF resume → PyPDF2 extracts the raw text
2. User pastes a job description
3. Both are sent to **OpenAI GPT-4** with a structured recruiter prompt
4. GPT-4 returns a match score, strengths, gaps, keywords, and recommendations
5. Results are parsed and displayed in a clean, color-coded Streamlit UI

---

## 📌 Future Improvements

- [ ] Support for DOCX resume uploads
- [ ] Export analysis report as PDF
- [ ] Side-by-side resume rewriting suggestions
- [ ] Batch analysis for multiple JDs

---

## 👩‍💻 Author

**Jaya Sree Lakshmi Annabathina**  
B.Tech – Artificial Intelligence & Machine Learning, SRM University AP  
[LinkedIn](#) | [GitHub](#)
