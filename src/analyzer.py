import re
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

SKILLS = [
    "python", "java", "sql", "mysql", "mongodb", "pandas", "numpy",
    "scikit-learn", "machine learning", "deep learning", "nlp",
    "natural language processing", "data analysis", "data visualization",
    "power bi", "tableau", "excel", "statistics", "tensorflow", "pytorch",
    "streamlit", "flask", "django", "html", "css", "javascript",
    "git", "aws", "azure", "docker", "rest api"
]

def normalize(text: str) -> str:
    return re.sub(r"\s+", " ", str(text).lower()).strip()

def find_skills(text: str) -> list[str]:
    normalized = normalize(text)
    found = []
    for skill in SKILLS:
        pattern = r"(?<![a-z0-9])" + re.escape(skill) + r"(?![a-z0-9])"
        if re.search(pattern, normalized):
            found.append(skill)
    return sorted(set(found))

def analyze_resume(resume_text: str, jobs: pd.DataFrame) -> dict:
    found = find_skills(resume_text)
    all_required = set()
    for item in jobs["required_skills"].fillna(""):
        all_required.update(s.strip().lower() for s in str(item).split(",") if s.strip())

    missing = sorted(all_required - set(found))
    denominator = len(all_required) or 1
    match_percent = round(len(set(found) & all_required) / denominator * 100)

    common_keywords = ["communication", "teamwork", "problem solving", "project", "internship", "certification"]
    present = [word for word in common_keywords if word in normalize(resume_text)]
    suggestions = [word for word in common_keywords if word not in present]

    return {
        "word_count": len(re.findall(r"\b\w+\b", resume_text)),
        "skills_found": found,
        "missing_skills": missing,
        "match_percent": match_percent,
        "keyword_suggestions": suggestions[:4],
    }

def recommend_jobs(resume_text: str, skills: list[str], jobs: pd.DataFrame, top_n: int = 5) -> pd.DataFrame:
    if jobs.empty:
        return jobs.assign(match_score=pd.Series(dtype=float))
    resume_profile = normalize(resume_text + " " + " ".join(skills))
    job_profiles = (
        jobs["job_title"].fillna("").astype(str) + " " +
        jobs["required_skills"].fillna("").astype(str) + " " +
        jobs["description"].fillna("").astype(str)
    ).map(normalize).tolist()

    corpus = [resume_profile] + job_profiles
    matrix = TfidfVectorizer(stop_words="english").fit_transform(corpus)
    scores = cosine_similarity(matrix[0:1], matrix[1:]).flatten()

    result = jobs.copy()
    result["match_score"] = (scores * 100).round().astype(int)
    return result.sort_values("match_score", ascending=False).head(top_n).reset_index(drop=True)
