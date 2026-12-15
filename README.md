# AI Resume Analyzer & Job Recommendation System

A beginner-to-intermediate Python, Data Science and Machine Learning portfolio project.

## Features
- Upload PDF, DOCX or TXT resumes
- Extract resume text
- Identify known technical skills
- Compare skills with the included sample job dataset
- Recommend jobs using TF-IDF and cosine similarity
- Streamlit dashboard
- Unit tests with pytest

> This is an educational demo. Match scores are approximate text-similarity indicators, not hiring decisions.

## 1. Requirements
- Python 3.10 or newer
- Visual Studio Code
- Git

## 2. Open the project
Extract the ZIP, then open the `AI_Resume_Analyzer_Job_Recommendation` folder in VS Code.

## 3. Create a virtual environment

Windows PowerShell:
```powershell
py -m venv .venv
.venv\\Scripts\\Activate.ps1
```

If PowerShell blocks activation, use Command Prompt:
```bat
.venv\\Scripts\\activate.bat
```

## 4. Install packages
```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## 5. Run the application
```bash
streamlit run app.py
```
A local browser tab should open. Upload `sample_resume/sample_resume.txt` to test.

## 6. Run tests
Open a second terminal with the virtual environment activated:
```bash
pytest -q
```

## 7. Customize the dataset
Edit `data/jobs.csv`. Keep these columns:
- `job_title`
- `company`
- `location`
- `required_skills` (comma-separated)
- `description`

Add skills to `SKILLS` in `src/analyzer.py` if you want the analyzer to detect them.

## 8. Push to GitHub
Create a new empty repository on GitHub. Do not initialize it with a README if you already have this README locally.

In the VS Code terminal, from the project root:
```bash
git init
git add .
git commit -m "Build AI Resume Analyzer and Job Recommendation System"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/REPOSITORY-NAME.git
git push -u origin main
```
Replace the URL with your own repository URL.

If Git says `remote origin already exists`:
```bash
git remote set-url origin https://github.com/YOUR-USERNAME/REPOSITORY-NAME.git
```

If Git says `src refspec main does not match any`, first make sure at least one commit exists:
```bash
git status
git add .
git commit -m "Initial commit"
git branch -M main
git push -u origin main
```

## Project flow
1. Streamlit receives the uploaded file.
2. `resume_parser.py` extracts text from the file.
3. `analyzer.py` detects skills and compares them with job requirements.
4. TF-IDF converts resume/job text into numeric vectors.
5. Cosine similarity ranks the sample job records.
6. Streamlit displays the analysis and recommendations.

## Interview explanation
"I built a Python-based resume analyzer using Streamlit. It extracts text from PDF, DOCX and TXT files, identifies technical skills using keyword matching, and recommends relevant sample roles using TF-IDF vectorization and cosine similarity. I used pandas for dataset handling and pytest for basic testing."

## Current limitations and future improvements
- Scanned PDFs need OCR before text extraction.
- Skill detection uses a curated keyword list; synonyms and context are not fully understood.
- The included job data is sample data, not live vacancies.
- Future improvements: OCR, semantic embeddings, live job APIs, user accounts, resume section detection, and downloadable reports.
