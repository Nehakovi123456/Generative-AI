
import pandas as pd
import numpy as np
import re
import pickle
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report
import nltk
from nltk.corpus import stopwords

# Download stopwords
nltk.download('stopwords')

# Define Skill Database and Keywords
SKILL_DB = [
    "python", "java", "c", "c++", "html", "css", "javascript",
    "machine learning", "deep learning", "sql", "mongodb",
    "react", "node", "data analysis", "nlp", "ai", "ml",
    "tensorflow", "pytorch", "docker", "kubernetes", "aws",
    "azure", "git", "flask", "django", "fastapi", "pandas",
    "numpy", "scikit-learn", "data science", "analytics"
]

EXPERIENCE_KEYWORDS = [
    "developed", "managed", "led", "created", "designed",
    "implemented", "built", "architected", "optimized",
    "years of experience", "work experience", "internship"
]

PROJECT_KEYWORDS = [
    "project", "portfolio", "built", "created", "developed",
    "implemented", "designed", "application", "system", "website"
]

def create_resume_dataset():
    """Create a custom resume dataset with IT and Marketing profiles"""
    
    resumes = [
        # IT Resumes
        "Python developer with 5 years experience in machine learning and deep learning. Skilled in TensorFlow, PyTorch, scikit-learn. Built multiple AI projects including NLP chatbots.",
        "Full stack developer proficient in JavaScript, React, Node.js, MongoDB. Developed 10+ web applications. Experience with HTML, CSS, and REST APIs.",
        "Data scientist with expertise in Python, SQL, data analysis, and machine learning. Created predictive models using scikit-learn and pandas. Strong analytical skills.",
        "Software engineer specializing in Java, C++, and Python. Led development of distributed systems. Experience with Docker, Kubernetes, and cloud platforms AWS.",
        "AI/ML engineer with deep learning expertise. Implemented computer vision projects using TensorFlow and PyTorch. Skilled in NLP and data preprocessing.",
        "Backend developer with Node.js, Python Flask, FastAPI experience. Built scalable REST APIs. Proficient in SQL and MongoDB databases.",
        "Web developer skilled in HTML, CSS, JavaScript, React. Created responsive websites. Experience with Git version control and agile methodologies.",
        "Data analyst with SQL, Python, and data visualization skills. Performed statistical analysis. Created dashboards using pandas and numpy.",
        
        # Marketing Resumes
        "Marketing manager with 7 years experience in digital marketing campaigns. Expert in SEO, SEM, social media marketing. Increased brand awareness by 300%.",
        "Content marketing specialist skilled in copywriting, content strategy, and social media management. Created engaging campaigns across multiple platforms.",
        "Brand manager with expertise in market research, consumer behavior analysis. Led successful product launches and rebranding initiatives.",
        "Digital marketing expert proficient in Google Ads, Facebook advertising, email marketing. Generated high ROI campaigns with data-driven strategies.",
        "Social media manager experienced in community management, influencer partnerships. Grew follower base by 500% through creative campaigns.",
        "Marketing analyst with strong analytical skills in market segmentation and competitive analysis. Used Excel and analytics tools for insights.",
        "Public relations specialist skilled in media relations, press release writing. Built strong relationships with journalists and media outlets.",
        "Product marketing manager with B2B and B2C experience. Developed go-to-market strategies and positioning for new products."
    ]
    
    labels = ['IT'] * 8 + ['Marketing'] * 8
    
    df = pd.DataFrame({
        'resume': resumes,
        'label': labels
    })
    
    return df

print("Creating resume dataset...")
df = create_resume_dataset()
print(f"Dataset created with {len(df)} resumes")

print("\nPreprocessing and extracting features...")

stop_words = set(stopwords.words('english'))

tfidf_vectorizer = TfidfVectorizer(
    max_features=100,
    stop_words='english',
    lowercase=True,
    ngram_range=(1, 2)
)

X = tfidf_vectorizer.fit_transform(df['resume'])
y = df['label']

print(f"Feature matrix shape: {X.shape}")

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.3, random_state=42, stratify=y
)

print("\nTraining Logistic Regression model...")

model = LogisticRegression(max_iter=1000, random_state=42)
model.fit(X_train, y_train)

print("Model training completed!")

predictions = model.predict(X_test)
accuracy = accuracy_score(y_test, predictions)
print(f"\nModel Accuracy: {accuracy * 100:.2f}%")

print("\nSaving model and vectorizer...")

with open('resume_classifier_model.pkl', 'wb') as f:
    pickle.dump(model, f)

with open('tfidf_vectorizer.pkl', 'wb') as f:
    pickle.dump(tfidf_vectorizer, f)

print("Model and vectorizer saved successfully!")
