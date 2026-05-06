# 🚀 AI-Powered Code Review & Bug Risk Analyzer

An intelligent multi-language static code analysis platform that analyzes source code for complexity, maintainability, and bug-prone patterns using Machine Learning and heuristic analysis.

---

## 📌 Features

### ✅ Multi-Language Support
- Python
- Java
- C
- C++

### ✅ Static Code Analysis
- Cyclomatic complexity detection
- Function length analysis
- Argument count analysis
- Maintainability scoring

### ✅ Machine Learning Integration
- Random Forest classifier
- Bug-risk prediction
- Intelligent quality assessment

### ✅ AI-Based Review Suggestions
- Code optimization recommendations
- Refactoring suggestions
- Clean coding best practices
- Maintainability insights

### ✅ Interactive Dashboard
- Modern responsive UI
- Real-time code analysis
- Code preview section
- Risk indicators & score visualization

---

# 🛠 Tech Stack

| Technology | Usage |
|---|---|
| Python | Core Backend |
| Flask | Web Framework |
| Scikit-learn | Machine Learning |
| Random Forest | Bug Risk Prediction |
| AST Parsing | Python Static Analysis |
| HTML/CSS | Frontend UI |
| Radon | Cyclomatic Complexity |

---

# 🧠 System Architecture

```text
User Code
   ↓
Flask Web Interface
   ↓
Language Detection
   ↓
Static Analysis Engine
(AST + Heuristic Parsing)
   ↓
Feature Extraction
   ↓
Random Forest Classifier
   ↓
Bug Risk Prediction
   ↓
AI Review & Suggestions
   ↓
Interactive Dashboard Output
```

---

# 📂 Project Structure

```text
ai-code-review-analyzer/
│
├── app.py
├── parser.py
├── model.py
├── llm_pipeline.py
├── main.py
├── test.py
├── requirements.txt
└── README.md
```

---

# ⚙️ Installation

## 1️⃣ Clone Repository

```bash
git clone https://github.com/kushagriroy/ai-code-review-analyzer.git
```

---

## 2️⃣ Navigate to Project

```bash
cd ai-code-review-analyzer
```

---

## 3️⃣ Create Virtual Environment

```bash
python -m venv .venv
```

Activate environment:

### Windows
```bash
.venv\Scripts\activate
```

---

## 4️⃣ Install Dependencies

```bash
pip install flask scikit-learn joblib radon
```

---

# ▶️ Run Application

## Train Model

```bash
python model.py
```

---

## Start Flask Server

```bash
python app.py
```

---

## Open Browser

```text
http://127.0.0.1:5000
```

---

# 🧪 Sample Test Code

## Python

```python
def process_data(user, password, token, email, phone, address, otp):

    result = []

    for i in range(100):

        if i % 2 == 0:

            if i > 20:

                if i < 90:

                    result.append(i)

    return sum(result)
```

---

# 📊 Metrics Analyzed

- Cyclomatic Complexity
- Function Length
- Argument Count
- Maintainability Score
- Code Quality Score
- Bug Risk Probability

---

# 🔥 Future Improvements

- Real LLM integration (OpenAI/Gemini)
- VS Code Extension
- CI/CD GitHub Integration
- Docker Deployment
- Real-time Collaboration
- Database Support
- Advanced Security Analysis

---

# 📸 UI Preview

_Add screenshots here after uploading images to GitHub._

---

# 👨‍💻 Author

### Kushagri Roy

GitHub:
https://github.com/kushagriroy

---

# ⭐ If you liked this project

Give it a star on GitHub ⭐
