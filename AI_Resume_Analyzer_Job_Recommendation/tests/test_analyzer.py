import pandas as pd
from src.analyzer import find_skills, analyze_resume, recommend_jobs

def sample_jobs():
    return pd.DataFrame([
        {"job_title":"Python Intern","company":"Demo","location":"Remote",
         "required_skills":"python, sql, pandas","description":"Work with data"}
    ])

def test_find_skills():
    assert "python" in find_skills("I use Python and SQL.")

def test_analyze_resume():
    result = analyze_resume("Python SQL communication", sample_jobs())
    assert "python" in result["skills_found"]
    assert result["word_count"] > 0

def test_recommend_jobs():
    result = recommend_jobs("Python SQL pandas data", ["python", "sql", "pandas"], sample_jobs())
    assert len(result) == 1
    assert "match_score" in result.columns
