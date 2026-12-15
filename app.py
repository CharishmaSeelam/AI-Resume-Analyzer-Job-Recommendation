import streamlit as st
import pandas as pd
from pathlib import Path
from src.resume_parser import extract_text
from src.analyzer import analyze_resume, recommend_jobs

ROOT = Path(__file__).parent
DATA_PATH = ROOT / "data" / "jobs.csv"

st.set_page_config(page_title="AI Resume Analyzer", page_icon="📄", layout="wide")
st.title("📄 AI Resume Analyzer & Job Recommendation System")
st.caption("A learning project that extracts resume text, identifies skills, and recommends matching sample jobs.")

@st.cache_data
def load_jobs():
    return pd.read_csv(DATA_PATH).fillna("")

jobs = load_jobs()

with st.sidebar:
    st.header("Project settings")
    st.write("Supported formats: PDF, DOCX, TXT")
    st.info("Your uploaded resume is processed in this app session. This demo does not submit it to employers.")

uploaded = st.file_uploader("Upload your resume", type=["pdf", "docx", "txt"])

if uploaded:
    try:
        resume_text = extract_text(uploaded)
        if not resume_text.strip():
            st.error("No readable text was found. If this is a scanned PDF, run OCR first or upload a text-based PDF.")
            st.stop()

        result = analyze_resume(resume_text, jobs)
        st.subheader("Resume analysis")
        a, b, c = st.columns(3)
        a.metric("Words detected", result["word_count"])
        b.metric("Skills found", len(result["skills_found"]))
        c.metric("Matched skills", f'{result["match_percent"]}%')

        st.progress(result["match_percent"] / 100)
        st.write("**Skills identified**")
        if result["skills_found"]:
            st.write(", ".join(result["skills_found"]))
        else:
            st.warning("No known skills detected. Add relevant technical skills in your resume.")

        left, right = st.columns(2)
        with left:
            st.markdown("#### Skills to consider adding")
            st.write(", ".join(result["missing_skills"]) if result["missing_skills"] else "No gaps against the sample job dataset.")
        with right:
            st.markdown("#### Resume keyword suggestions")
            st.write(", ".join(result["keyword_suggestions"]) if result["keyword_suggestions"] else "Your resume includes several useful keywords.")

        st.divider()
        st.subheader("Recommended jobs")
        recs = recommend_jobs(resume_text, result["skills_found"], jobs, top_n=5)
        if recs.empty:
            st.info("No job records are available.")
        else:
            display = recs[["job_title", "company", "location", "required_skills", "match_score"]].copy()
            display["match_score"] = display["match_score"].map(lambda x: f"{x}%")
            st.dataframe(display, use_container_width=True, hide_index=True)

        with st.expander("View extracted resume text"):
            st.text_area("Extracted text", resume_text, height=250)

        st.caption("Scores are approximate keyword/content similarity indicators for this educational demo—not a hiring decision or a guarantee of job fit.")
    except Exception as exc:
        st.error(f"Could not process this file: {exc}")
else:
    st.info("Upload a resume to start. You can test the app with the sample resume in the sample_resume folder.")
    st.markdown("### What this project demonstrates")
    st.markdown("- PDF/DOCX/TXT text extraction\n- Skill identification and gap analysis\n- TF-IDF and cosine-similarity job recommendations\n- Streamlit dashboard and unit tests")
