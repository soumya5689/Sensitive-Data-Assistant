# 🛡️ AI Compliance & Sensitive Data Assistant

An AI-powered document security and compliance platform that detects sensitive information, classifies document risk, generates AI-powered compliance reports, and enables users to ask questions about uploaded documents.

---

## 🚀 Features

- 📂 Upload PDF, TXT, and CSV documents
- 🔍 Detect sensitive and confidential information
- 📊 Automatic document risk classification
- 🤖 AI-generated compliance & security report
- 🔒 Sensitive data masking
- 💬 AI-powered document question answering
- 📥 Download AI compliance report
- 📈 Interactive Streamlit dashboard with analytics

---

# 🖼️ Application Preview

## 🏠 Home Screen

Upload PDF, TXT, or CSV documents and start the analysis.

![Home](screenshots/home.png)

---

## 📊 Dashboard

Displays document overview, detected sensitive information, risk score, summary cards, charts, and analytics.

![Dashboard](screenshots/data.png)

---

## 🔒 Masked Sensitive Data

Sensitive information is automatically masked before being displayed to protect confidential data.

![Masked Data](screenshots/masked.png)

---

## 🤖 AI Compliance Report

AI-generated compliance report containing executive summary, compliance observations, security risks, and recommended remediation steps.

![AI Report](screenshots/report.png)

---

## 💬 Document Question Answering

Users can ask natural language questions about the uploaded document using Gemini AI.

![Document QA](screenshots/QA.png)

---

# 📌 Supported File Formats

- PDF
- TXT
- CSV

---

# 🔍 Sensitive Data Detection

The application automatically detects:

- Aadhaar Numbers
- PAN Numbers
- Email Addresses
- Phone Numbers
- Credit Card Numbers
- Bank Account Numbers
- IFSC Codes
- Employee IDs
- API Keys
- Passwords
- Confidential Business Keywords

---

# 🚨 Risk Classification

The uploaded document is automatically classified into:

- 🟢 Low Risk
- 🟡 Medium Risk
- 🔴 High Risk

Risk is calculated using a weighted scoring mechanism based on the detected sensitive information.

---

# 🤖 AI Compliance Report

The application uses **Google Gemini AI** to generate:

- Executive Summary
- Compliance Observations
- Security Risks
- Suggested Remediation Steps

---

# 💬 AI Document Question Answering

Users can ask questions such as:

- What sensitive information exists?
- Summarize this document.
- What compliance risks are identified?
- Does this document contain passwords?
- How many email addresses are present?
- Does this document contain confidential business information?

---

# 🔒 Data Masking

Sensitive information is masked before being displayed.

| Original | Masked |
|----------|---------|
| rahul@gmail.com | rah***@gmail.com |
| ABCDE1234F | ABCDE****F |
| 1234 5678 9012 | XXXX XXXX 9012 |

---

# 🛠️ Technology Stack

## Frontend

- Streamlit
- HTML
- CSS

## Backend

- Python

## AI & LLM

- Google Gemini
- LangChain

## NLP

- Regular Expressions (Regex)

## Data Processing

- Pandas
- PyMuPDF

## Visualization

- Plotly
- Streamlit AgGrid

---

# 🏗️ Project Architecture

```text
                 User Uploads Document
                         │
                         ▼
                 Document Parser
         (PDF / TXT / CSV Extraction)
                         │
                         ▼
           Sensitive Data Detection
             (Regex Pattern Matching)
                         │
                         ▼
            Risk Classification Engine
                         │
                         ▼
               Sensitive Data Masking
                         │
                         ▼
          AI Compliance Report (Gemini)
                         │
                         ▼
          AI Document Question Answering
```

---

# 📁 Project Structure

```text
Sensitive-Data-Assistant/
│
├── app.py
├── config.py
├── requirements.txt
├── README.md
│
├── assets/
│   └── style.css
│
├── screenshots/
│   ├── home.png
│   ├── data.png
│   ├── masked.png
│   ├── report.png
│   └── QA.png
│
├── modules/
│   ├── parser.py
│   ├── detector.py
│   ├── classifier.py
│   ├── compliance.py
│   ├── chatbot.py
│   └── redactor.py
│
├── utils/
│   ├── regex_patterns.py
│   └── constants.py
│
├── uploads/
└── chroma_db/
```

---

# ⚙️ Setup Instructions

## Clone Repository

```bash
git clone https://github.com/yourusername/Sensitive-Data-Assistant.git
```

## Navigate into Project

```bash
cd Sensitive-Data-Assistant
```

## Create Virtual Environment

```bash
python -m venv venv
```

### Activate

Windows

```bash
venv\Scripts\activate
```

Linux / macOS

```bash
source venv/bin/activate
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Configure Environment Variables

Create a `.env` file in the project root.

```env
GOOGLE_API_KEY=YOUR_GEMINI_API_KEY
```

---

## Run the Application

```bash
streamlit run app.py
```

---

# 🧠 AI / ML Approach

The application follows a hybrid AI architecture.

### 1. Rule-Based Detection

Regular Expressions detect structured sensitive information such as:

- Emails
- PAN Numbers
- Aadhaar Numbers
- Phone Numbers
- Passwords
- API Keys
- Employee IDs

---

### 2. Risk Classification

Each sensitive information type is assigned a predefined risk weight.

The final document risk score is calculated based on:

- Number of detected entities
- Risk weight of each entity

The final document is classified as:

- Low
- Medium
- High

---

### 3. Gemini AI

Google Gemini is used to generate:

- Compliance Reports
- Executive Summaries
- Security Recommendations
- Document Question Answering

---

# 🚧 Challenges Faced

- Handling multiple document formats
- Designing reusable detection modules
- Masking sensitive information before display
- Creating a weighted risk classification engine
- Integrating Gemini AI with LangChain
- Designing an interactive dashboard for compliance analysis

---

# 🚀 Future Improvements

- OCR support for scanned PDFs
- Multi-document analysis
- ChromaDB / FAISS based RAG
- Role-based authentication
- Audit logging
- PDF report generation
- Cloud deployment with authentication
- REST API version
- React Frontend
- Docker Support

---

# 📌 Evaluation Criteria Covered

✅ Document Upload

✅ Sensitive Data Detection

✅ Risk Classification

✅ AI Compliance Summary

✅ Document Question Answering

✅ Data Masking

✅ Interactive Dashboard

✅ AI/ML Integration

---

# 👨‍💻 Author

**Soumya Kanta Sahoo**

AI Engineer | Data Engineer | Python Developer

---

## ⭐ If you found this project useful, please consider giving it a Star.