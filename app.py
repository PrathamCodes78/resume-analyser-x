# app.py - Updated with CORS support for browser/mobile access
# Install flask-cors: pip install flask-cors

from flask import Flask, request, jsonify
from flask_cors import CORS
from pdfminer.high_level import extract_text
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import io

app = Flask(__name__)

# Allow requests from any origin (browser, mobile, Java client)
CORS(app)

# -------------------------------------------------------
# Extract text from uploaded PDF file
# -------------------------------------------------------
def extract_text_from_pdf(pdf_file):
    try:
        pdf_bytes = pdf_file.read()
        pdf_stream = io.BytesIO(pdf_bytes)
        text = extract_text(pdf_stream)
        text = text.lower()
        text = " ".join(text.split())
        return text
    except Exception as e:
        raise ValueError(f"Failed to extract text from PDF: {str(e)}")

# -------------------------------------------------------
# Calculate match score using TF-IDF and Cosine Similarity
# -------------------------------------------------------
def calculate_match_score(resume_text, job_description):
    try:
        documents = [resume_text, job_description.lower()]
        vectorizer = TfidfVectorizer(stop_words="english")
        tfidf_matrix = vectorizer.fit_transform(documents)
        similarity = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:2])
        match_score = round(float(similarity[0][0]) * 100, 2)
        return match_score
    except Exception as e:
        raise ValueError(f"Error during NLP processing: {str(e)}")

# -------------------------------------------------------
# Generate feedback based on score
# -------------------------------------------------------
def generate_feedback(score):
    if score >= 75:
        return "Excellent Match! Your resume is a strong fit for this job."
    elif score >= 50:
        return "Good Match! Your resume aligns well with the job description."
    elif score >= 25:
        return "Partial Match. Consider updating your resume with more relevant keywords."
    else:
        return "Poor Match. Your resume needs significant updates for this role."

# -------------------------------------------------------
# Main API Endpoint
# -------------------------------------------------------
@app.route('/analyze', methods=['POST'])
def analyze_resume():

    # Validate inputs
    if 'resume' not in request.files:
        return jsonify({"error": "No resume file provided."}), 400

    if 'job_description' not in request.form:
        return jsonify({"error": "No job description provided."}), 400

    resume_file   = request.files['resume']
    job_desc      = request.form['job_description'].strip()

    if resume_file.filename == '':
        return jsonify({"error": "No file selected."}), 400

    if not resume_file.filename.lower().endswith('.pdf'):
        return jsonify({"error": "Only PDF files are supported."}), 400

    if not job_desc:
        return jsonify({"error": "Job description cannot be empty."}), 400

    try:
        resume_text  = extract_text_from_pdf(resume_file)
        match_score  = calculate_match_score(resume_text, job_desc)
        feedback     = generate_feedback(match_score)

        return jsonify({
            "match_score" : match_score,
            "feedback"    : feedback
        }), 200

    except ValueError as e:
        return jsonify({"error": str(e)}), 500

# -------------------------------------------------------
# Health check endpoint
# -------------------------------------------------------
@app.route('/', methods=['GET'])
def health_check():
    return jsonify({"status": "API is running"}), 200

if __name__ == '__main__':
    app.run(debug=True)
