# AI Resume Analyzer 🤖

A lightweight, web-based application that evaluates how well a resume matches a specific job description. It extracts text from a PDF resume and compares it against a pasted job description using Natural Language Processing (TF-IDF and Cosine Similarity) to generate a match score and actionable feedback.

## 🚀 Features

* **PDF Parsing:** Extracts text directly from uploaded PDF files.
* **NLP Matching:** Uses `scikit-learn` to calculate TF-IDF vectors and Cosine Similarity for accurate keyword matching.
* **CORS Enabled:** The Flask backend accepts requests from cross-origin frontends (browser, mobile, etc.).
* **Responsive UI:** A clean, mobile-friendly frontend built with vanilla HTML, CSS, and JavaScript.

## 🛠️ Tech Stack

* **Backend:** Python, Flask, Flask-CORS
* **Machine Learning/NLP:** scikit-learn, numpy
* **PDF Processing:** pdfminer.six
* **Frontend:** HTML5, CSS3, JavaScript (Vanilla)

## 💻 Local Setup Instructions

### 1. Clone the repository
\`\`\`bash
git clone <your-repository-url>
cd <your-repository-folder>
\`\`\`

### 2. Set up a virtual environment (Recommended)
\`\`\`bash
python -m venv venv

# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate
\`\`\`

### 3. Install dependencies
Install the required Python packages listed in `requirements.txt`:
\`\`\`bash
pip install -r requirements.txt
\`\`\`

### 4. Run the Flask Backend
Start the local server:
\`\`\`bash
python app.py
\`\`\`
The API will run on `http://127.0.0.1:5000/`. You can verify it is running by visiting `http://127.0.0.1:5000/` in your browser to see the health check status.

### 5. Run the Frontend
1. Open `index.html` in your code editor.
2. Locate the `API_URL` constant near line 380:
   \`\`\`javascript
   const API_URL = "http://127.0.0.1:5000/analyze"; // Use this for local testing
   \`\`\`
3. Double-click the `index.html` file to open it in your web browser, or use an extension like Live Server.

## 📡 API Endpoints

### `GET /`
Health check endpoint to verify the server is running.
* **Response:** `{"status": "API is running"}` (200 OK)

### `POST /analyze`
Analyzes the resume against the job description.
* **Payload (FormData):**
    * `resume`: PDF file (multipart/form-data)
    * `job_description`: String
* **Success Response (200):**
    \`\`\`json
    {
      "match_score": 85.5,
      "feedback": "Excellent Match! Your resume is a strong fit for this job."
    }
    \`\`\`
* **Error Responses (400/500):**
    \`\`\`json
    {
      "error": "Reason for failure (e.g., Only PDF files are supported.)"
    }
    \`\`\`

## ☁️ Deployment Notes
When deploying the backend to a service like Render, Heroku, or AWS:
1. Ensure your host installs dependencies from `requirements.txt`.
2. Update the `API_URL` variable in `index.html` to point to your new live backend URL (e.g., `https://your-app.onrender.com/analyze`).
