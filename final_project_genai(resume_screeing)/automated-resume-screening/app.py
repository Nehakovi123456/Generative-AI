from flask import Flask, render_template, request, jsonify
from flask_cors import CORS
import pickle
import re
import PyPDF2
import io
import os

app = Flask(__name__)

# Enable CORS so the frontend can call the API even when opened directly from the file system
# or another origin (e.g., different port / host during development).
CORS(app, resources={r"/analyze": {"origins": "*"}})

# Load model and vectorizer with error handling
model = None
tfidf_vectorizer = None

try:
    with open('resume_classifier_model.pkl', 'rb') as f:
        model = pickle.load(f)
    print("✓ Model loaded successfully")
except FileNotFoundError:
    print("⚠ Warning: resume_classifier_model.pkl not found. Using fallback mode.")
except Exception as e:
    print(f"⚠ Error loading model: {e}")

try:
    with open('tfidf_vectorizer.pkl', 'rb') as f:
        tfidf_vectorizer = pickle.load(f)
    print("✓ Vectorizer loaded successfully")
except FileNotFoundError:
    print("⚠ Warning: tfidf_vectorizer.pkl not found. Using fallback mode.")
except Exception as e:
    print(f"⚠ Error loading vectorizer: {e}")

# Skill database
SKILL_DB = [
    # Core IT / software skills
    "python", "java", "c", "c++", "html", "css", "javascript",
    "machine learning", "deep learning", "sql", "mongodb",
    "react", "node", "node.js", "data analysis", "nlp", "ai", "ml",
    "tensorflow", "pytorch", "docker", "kubernetes", "aws",
    "azure", "git", "flask", "django", "fastapi", "pandas",
    "numpy", "scikit-learn", "data science", "analytics",

    # Marketing / business skills
    "digital marketing", "seo", "sem", "social media marketing",
    "social media", "google ads", "facebook advertising",
    "email marketing", "content marketing", "content strategy",
    "market research", "brand management", "product marketing",
    "public relations", "copywriting", "community management",
]

# Mapping from sets of skills to typical employment roles.
ROLE_SKILL_MAP = {
    # IT roles
    "Python Developer": ["python", "django", "flask", "fastapi"],
    "Full Stack Developer": ["javascript", "react", "node.js", "html", "css"],
    "Data Scientist": ["python", "data science", "data analysis", "machine learning", "pandas", "numpy"],
    "Software Engineer": ["java", "c++", "python", "docker", "kubernetes", "aws"],
    "AI/ML Engineer": ["machine learning", "deep learning", "tensorflow", "pytorch", "nlp"],
    "Backend Developer": ["python", "node.js", "flask", "fastapi", "sql", "mongodb"],
    "Web Developer": ["html", "css", "javascript", "react"],
    "Data Analyst": ["sql", "data analysis", "analytics", "pandas", "numpy"],

    # Marketing roles
    "Digital Marketing Manager": ["digital marketing", "seo", "sem", "social media marketing", "google ads"],
    "Content Marketing Specialist": ["content marketing", "content strategy", "copywriting", "email marketing"],
    "Social Media Manager": ["social media", "community management", "influencer", "content marketing"],
    "Marketing Analyst": ["analytics", "market research", "data analysis"],
    "Brand Manager": ["brand management", "market research"],
    "Product Marketing Manager": ["product marketing", "market research", "brand management"],
    "Public Relations Specialist": ["public relations", "copywriting"],
}

EXPERIENCE_KEYWORDS = [
    "developed", "managed", "led", "created", "designed",
    "implemented", "built", "architected", "optimized",
    "years of experience", "work experience", "internship"
]

PROJECT_KEYWORDS = [
    "project", "portfolio", "built", "created", "developed",
    "implemented", "designed", "application", "system", "website"
]

def extract_text_from_pdf(pdf_file):
    """Extract text from PDF file"""
    try:
        # Reset file pointer to beginning
        pdf_file.seek(0)
        pdf_reader = PyPDF2.PdfReader(io.BytesIO(pdf_file.read()))
        text = ""
        for page in pdf_reader.pages:
            text += page.extract_text()
        return text
    except Exception as e:
        print(f"PDF extraction error: {e}")
        return None

def extract_skills(text):
    """Extract skills from text"""
    text_lower = text.lower()
    found_skills = []
    
    for skill in SKILL_DB:
        if skill.lower() in text_lower:
            found_skills.append(skill)
    
    return found_skills

def detect_experience(text):
    """Detect experience in text"""
    text_lower = text.lower()
    experience_count = 0
    
    for keyword in EXPERIENCE_KEYWORDS:
        if keyword in text_lower:
            experience_count += 1
    
    years_pattern = r'(\d+)\s*(?:years?|yrs?)(?:\s+of)?\s+(?:experience|exp)'
    years_match = re.search(years_pattern, text_lower)
    years = int(years_match.group(1)) if years_match else 0
    
    return {
        'experience_keywords': experience_count,
        'years': years
    }

def detect_projects(text):
    """Detect projects in text"""
    text_lower = text.lower()
    project_count = 0
    
    for keyword in PROJECT_KEYWORDS:
        if keyword in text_lower:
            project_count += 1
    
    return project_count

def suggest_roles(resume_skills):
    """
    Suggest employment roles based on the skills detected in the resume.
    Returns a list of roles with a simple percentage score.
    """
    role_scores = []
    for role, role_skills in ROLE_SKILL_MAP.items():
        role_skills_set = set(role_skills)
        overlap = resume_skills.intersection(role_skills_set)
        if not overlap:
            continue

        score = len(overlap) / len(role_skills_set)
        role_scores.append({
            "role": role,
            "score": round(score * 100, 2),
            "matched_skills": list(overlap),
        })

    # Sort by score descending and return top few suggestions
    role_scores.sort(key=lambda r: r["score"], reverse=True)
    return role_scores[:3]


def calculate_fit_score(resume_text, job_description):
    """Calculate fit score and derive role suggestions."""
    resume_skills = set(extract_skills(resume_text))
    job_skills = set(extract_skills(job_description))
    
    if len(job_skills) > 0:
        skill_match = len(resume_skills.intersection(job_skills)) / len(job_skills)
    else:
        skill_match = 0
    
    exp_data = detect_experience(resume_text)
    exp_score = min(exp_data['years'] / 10, 1.0) * 0.5 + min(exp_data['experience_keywords'] / 5, 1.0) * 0.5
    
    project_count = detect_projects(resume_text)
    project_score = min(project_count / 5, 1.0)
    
    fit_score = (skill_match * 0.4 + exp_score * 0.3 + project_score * 0.3) * 100

    # Determine suggested roles from resume skills
    suggested_roles = suggest_roles(resume_skills)
    
    return {
        'fit_score': round(fit_score, 2),
        'matched_skills': list(resume_skills.intersection(job_skills)),
        'total_skills': list(resume_skills),
        'experience_years': exp_data['years'],
        'project_count': project_count,
        'suggested_roles': suggested_roles,
    }

def analyze_resume(resume_text, job_description):
    """Analyze resume"""
    # Fallback if model is not loaded
    if model is None or tfidf_vectorizer is None:
        category = "General"
        category_prob = [1.0]
    else:
        resume_vector = tfidf_vectorizer.transform([resume_text])
        category = model.predict(resume_vector)[0]
        category_prob = model.predict_proba(resume_vector)[0]
    
    fit_data = calculate_fit_score(resume_text, job_description)
    
    return {
        'category': category,
        'category_confidence': round(max(category_prob) * 100, 2),
        'fit_score': fit_data['fit_score'],
        'matched_skills': fit_data['matched_skills'],
        'total_skills': fit_data['total_skills'],
        'experience_years': fit_data['experience_years'],
        'project_count': fit_data['project_count'],
        'suggested_roles': fit_data['suggested_roles'],
    }

@app.route('/')
def index():
    """Single-page dashboard with resume screening UI."""
    return render_template('index.html')

@app.route('/analyze', methods=['POST'])
def analyze():
    try:
        job_description = request.form.get('job_description', '')
        
        if not job_description:
            return jsonify({'success': False, 'error': 'Job description is required'}), 400
        
        files = request.files.getlist('resumes')
        
        if not files or all(f.filename == '' for f in files):
            return jsonify({'success': False, 'error': 'At least one resume file is required'}), 400
        
        results = []
        
        # Handle multiple resume files
        for file in files:
            if file.filename == '':
                continue
            
            try:
                # Reset file pointer
                file.seek(0)
                
                # Extract text from PDF or plain text
                if file.filename.endswith('.pdf'):
                    resume_text = extract_text_from_pdf(file)
                    if not resume_text:
                        print(f"Warning: Could not extract text from {file.filename}")
                        continue
                else:
                    file.seek(0)
                    resume_text = file.read().decode('utf-8', errors='ignore')
                
                if not resume_text or len(resume_text.strip()) == 0:
                    print(f"Warning: {file.filename} is empty")
                    continue
                
                # Analyze resume
                result = analyze_resume(resume_text, job_description)
                result['filename'] = file.filename
                results.append(result)
            
            except Exception as file_err:
                print(f"Error processing {file.filename}: {file_err}")
                import traceback
                traceback.print_exc()
                continue
        
        if not results:
            return jsonify({'success': False, 'error': 'Could not process any resumes. Please check file formats.'}), 400
        
        # Rank by fit score
        results.sort(key=lambda x: x['fit_score'], reverse=True)
        
        # Add rank
        for i, result in enumerate(results, 1):
            result['rank'] = i
        
        print(f"Successfully analyzed {len(results)} resumes")
        return jsonify({'success': True, 'results': results}), 200
    
    except Exception as e:
        print(f"Analyze endpoint error: {e}")
        import traceback
        traceback.print_exc()
        return jsonify({'success': False, 'error': f'Server error: {str(e)}'}), 500

if __name__ == '__main__':
    print("Starting Flask server on http://127.0.0.1:5000")
    app.run(debug=True, host='127.0.0.1', port=5000)