Recruiters spend hours reading every resume to find the best fit.
This process is:

⏳ Time-consuming

👀 Prone to human error

💸 Expensive for companies

We solve this by automating resume shortlisting using LLMs, making the recruitment process faster, objective, and scalable.

🚀 Features

✔ Upload PDF/Doc resumes
✔ Read resume text using OCR/Text extraction
✔ Score candidates based on:

Skills relevance

Experience match

Education fit

Overall profile strength

✔ Provide AI-based feedback (Human-like text)
✔ Gives shortlist / reject decision automatically

🛠️ Tech Stack
Technology	Use
Python	Backend development
Flask	REST API for model inference
LangChain & LLM	Resume understanding & scoring
PyPDF2 / Docx	Resume text extraction
Google Colab	Model training / testing environment
🧩 System Architecture
User Upload (Resume) + Job Description
                |
        Resume Text Extractor
                |
       LLM Scoring & Evaluation
                |
       AI-Based Summary + Decision
                |
             Output to User

🧪 Workflow

Upload a resume file (PDF/Doc).

Extract text from the resume using Python libraries.

Pass both Resume + Job Description to a Large Language Model.

Model compares skills, education, and experience.

Generates:

Match Score

Key Strengths

Missing Skills

Final Shortlist Decision (Yes/No)

🏆 Final Output Example
⭐ Candidate Score: 82/100  
🎯 Result: SHORTLISTED  
💬 Reason: Strong skill match with Python, SQL, and ML; 2 years experience; good academic background.

📂 Project Structure
📦 GenAI-Resume-Screening
 ┣ 📄 app.py             # Flask backend
 ┣ 📄 model.py           # LLM logic & scoring
 ┣ 📄 utils.py           # PDF/Doc text extraction
 ┣ 📁 templates          # Frontend HTML
 ┣ 📁 uploads            # Uploaded resumes
 ┗ 📄 requirements.txt   # Dependencies

🚧 Future Enhancements

🔮 Support multiple resume formats (images, LinkedIn)
🔮 Multi-language resume screening
🔮 HR Dashboard & analytics visualization
🔮 Integration with ATS (Application Tracking System)

👨‍💼 Use Case

Ideal for:

HR recruiters

Placement cells

AI-powered job portals

Companies with mass hiring needs