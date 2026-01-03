# 📄 Resume ATS & Action Verb Analyzer

A comprehensive Python application for analyzing resumes to improve ATS (Applicant Tracking System) compatibility, action verb quality, readability, and overall resume effectiveness.

## 🎯 Problem Statement

Many job seekers struggle with:
- **ATS Rejection**: Resumes get filtered out by Applicant Tracking Systems due to missing keywords
- **Weak Language**: Using weak action verbs that don't demonstrate impact
- **Poor Readability**: Complex sentences that are hard to parse
- **Missing Metrics**: Lack of quantifiable achievements
- **Passive Voice**: Overuse of passive voice constructions

This tool addresses all these issues by providing comprehensive analysis and actionable suggestions.

## ✨ Features

### 🔑 ATS Keyword Analysis
- Analyzes resume against role-specific keyword sets
- Identifies missing keywords for Software Engineer, Data Science, and Web Developer roles
- Calculates keyword match score

### ⚡ Action Verb Analysis
- Detects strong action verbs (achieved, delivered, optimized, etc.)
- Identifies weak verbs (worked, did, made, etc.)
- Provides specific replacement suggestions

### 📖 Readability Analysis
- Flesch Reading Ease score
- Average sentence length
- Passive voice detection
- Clarity checks for numbers and metrics

### 💡 Smart Suggestions
- Verb replacement recommendations
- Missing keyword suggestions
- Metric addition recommendations
- Passive voice fixes with examples

### 📊 Comprehensive Scoring
- **Overall ATS Score** (0-100) calculated as:
  - 40% ATS Keywords
  - 30% Action Verb Quality
  - 20% Readability
  - 10% Clarity Checks

## 🏗️ Architecture

```
Resume ATS & Action Verb Analyzer/
│
├── src/
│   ├── __init__.py
│   ├── verbs.py              # Action verb lists and analysis
│   ├── ats_keywords.py       # Role-specific keyword sets
│   ├── analyzer.py           # Main analysis engine
│   └── suggestions.py        # Suggestion generation
│
├── app.py                    # Streamlit UI application
├── api.py                    # FastAPI REST API server
├── requirements.txt          # Python dependencies
├── setup.py                  # Setup script for NLP models
└── README.md                 # This file
```

### Module Breakdown

1. **verbs.py**: Contains lists of strong and weak action verbs, with functions to find them in text and suggest replacements.

2. **ats_keywords.py**: Predefined keyword sets for different job roles (Software Engineer, Data Science, Web Developer) with analysis functions.

3. **analyzer.py**: Core analysis engine that:
   - Computes readability metrics using `textstat`
   - Detects passive voice patterns
   - Analyzes resume structure
   - Checks for clarity (numbers, metrics, impact)
   - Generates comprehensive reports

4. **suggestions.py**: Suggestion engine that provides:
   - Verb replacement suggestions
   - Missing keyword recommendations
   - Metric addition guidance
   - Passive voice fixes

5. **app.py**: Streamlit web interface with:
   - Text input area
   - Job role selection
   - Interactive results display
   - Tabbed interface for different analysis aspects

6. **api.py**: FastAPI REST API with:
   - POST `/analyze` endpoint
   - JSON request/response format
   - CORS support

## 🚀 Getting Started

### Prerequisites

- Python 3.8 or higher
- pip package manager

### Installation

1. **Clone or download this repository**

2. **Create a virtual environment (recommended)**
   ```bash
   python -m venv venv
   
   # On Windows
   venv\Scripts\activate
   
   # On macOS/Linux
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Download NLP models (if needed)**
   ```bash
   python setup.py
   ```
   
   Or manually:
   ```bash
   python -m nltk.downloader punkt stopwords
   python -m spacy download en_core_web_sm
   ```

### Running the Application

#### Option 1: Streamlit UI (Recommended)

```bash
streamlit run app.py
```

The application will open in your browser at `http://localhost:8501`

#### Option 2: FastAPI Server

```bash
uvicorn api:app --reload
```

The API will be available at `http://localhost:8000`

- API Documentation: `http://localhost:8000/docs`
- Health Check: `http://localhost:8000/health`

### API Usage Example

```bash
curl -X POST "http://localhost:8000/analyze" \
  -H "Content-Type: application/json" \
  -d '{
    "text": "Software Engineer with 5 years of experience. Developed web applications using Python and React. Improved system performance by 40%.",
    "role": "software engineer"
  }'
```

## 📸 Usage Screenshots

### Main Interface
- Clean, intuitive Streamlit interface
- Job role dropdown selection
- Large text area for resume input
- Real-time analysis results

### Analysis Results
- **Overall ATS Score**: Visual progress bar and score display
- **Keywords Tab**: Found vs missing keywords
- **Action Verbs Tab**: Strong vs weak verb analysis
- **Readability Tab**: Readability metrics and clarity checks
- **Suggestions Tab**: Actionable improvement recommendations
- **Full Report Tab**: Complete JSON analysis report

## 🔧 Configuration

### Adding Custom Keywords

Edit `src/ats_keywords.py` to add role-specific keywords:

```python
custom_role_keywords = [
    "keyword1", "keyword2", "keyword3"
]
```

### Modifying Scoring Weights

Edit `src/analyzer.py` in the `generate_report()` function:

```python
ats_score = (
    keyword_analysis["keyword_score"] * 0.40 +  # ATS Keywords
    action_verb_score * 0.30 +                  # Action Verbs
    readability["readability_score"] * 0.20 +    # Readability
    clarity["clarity_score"] * 0.10              # Clarity
)
```

### Adding New Action Verbs

Edit `src/verbs.py` to add verbs to `strong_action_verbs` or `weak_verbs` lists.

## 🧪 Testing

Test the analyzer with sample resume text:

```python
from src.analyzer import generate_report

sample_resume = """
Software Engineer
• Developed web applications using Python and React
• Improved system performance by 40%
• Led a team of 5 developers
"""

report = generate_report(sample_resume, "software engineer")
print(f"ATS Score: {report['overall_ats_score']}")
```

## 📈 Future Improvements

- [ ] **Machine Learning Integration**: Train models on successful resumes
- [ ] **More Job Roles**: Expand keyword sets for additional roles (Product Manager, DevOps, etc.)
- [ ] **Resume Parsing**: Support PDF and DOCX file uploads
- [ ] **Comparison Tool**: Compare multiple resume versions
- [ ] **Export Functionality**: Export analysis reports as PDF
- [ ] **Historical Tracking**: Track resume improvements over time
- [ ] **Industry-Specific Analysis**: Industry-specific keyword sets
- [ ] **Integration with Job Boards**: Analyze job descriptions and match keywords
- [ ] **Advanced NLP**: Use spaCy for better sentence analysis
- [ ] **Multi-language Support**: Support for resumes in different languages

## 🤝 Contributing

Contributions are welcome! Areas for contribution:
- Additional keyword sets for new job roles
- Improved verb replacement suggestions
- Better passive voice detection
- Enhanced readability metrics
- UI/UX improvements

## 📝 License

This project is open source and available for educational and personal use.

## 🙏 Acknowledgments

- Built with [Streamlit](https://streamlit.io/) for the UI
- Uses [FastAPI](https://fastapi.tiangolo.com/) for the API
- Leverages [textstat](https://github.com/shivam5992/textstat) for readability analysis
- NLP capabilities from [spaCy](https://spacy.io/) and [NLTK](https://www.nltk.org/)

## 📧 Support

For issues, questions, or suggestions, please open an issue in the repository.

---

**Built with ❤️ to help job seekers create better resumes**

