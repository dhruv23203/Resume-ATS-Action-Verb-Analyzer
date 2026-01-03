"""
ATS Keywords Module
Contains predefined keyword sets for different job roles.
"""

# Keywords for Software Engineer role
software_engineer_keywords = [
    "python", "java", "javascript", "typescript", "c++", "c#", "go", "rust",
    "react", "angular", "vue", "node.js", "express", "django", "flask",
    "spring", "microservices", "api", "rest", "graphql", "docker", "kubernetes",
    "aws", "azure", "gcp", "cloud", "ci/cd", "jenkins", "git", "github",
    "agile", "scrum", "test-driven", "tdd", "unit testing", "integration testing",
    "database", "sql", "nosql", "mongodb", "postgresql", "mysql", "redis",
    "algorithm", "data structure", "system design", "architecture", "scalability",
    "performance", "optimization", "debugging", "code review", "version control",
    "machine learning", "ai", "devops", "infrastructure", "security", "authentication",
    "authorization", "oauth", "jwt", "encryption", "ssl", "tls"
]

# Keywords for Data Science role
data_science_keywords = [
    "python", "r", "sql", "pandas", "numpy", "scikit-learn", "tensorflow",
    "pytorch", "keras", "machine learning", "deep learning", "neural networks",
    "data analysis", "data visualization", "matplotlib", "seaborn", "plotly",
    "tableau", "power bi", "statistics", "regression", "classification", "clustering",
    "nlp", "natural language processing", "computer vision", "time series",
    "feature engineering", "model training", "model evaluation", "cross-validation",
    "hyperparameter tuning", "a/b testing", "experimentation", "hypothesis testing",
    "data cleaning", "data preprocessing", "etl", "data pipeline", "big data",
    "hadoop", "spark", "hive", "kafka", "airflow", "jupyter", "notebook",
    "aws", "azure", "gcp", "s3", "redshift", "snowflake", "databricks",
    "recommendation system", "predictive modeling", "forecasting", "anomaly detection"
]

# Keywords for Web Developer role
web_developer_keywords = [
    "html", "css", "javascript", "typescript", "react", "angular", "vue",
    "node.js", "express", "next.js", "nuxt", "svelte", "jquery", "bootstrap",
    "tailwind", "sass", "less", "responsive design", "mobile-first", "ui/ux",
    "frontend", "backend", "full-stack", "rest api", "graphql", "json",
    "ajax", "fetch", "axios", "webpack", "babel", "npm", "yarn", "package.json",
    "git", "github", "gitlab", "version control", "agile", "scrum",
    "testing", "jest", "mocha", "cypress", "selenium", "unit testing",
    "integration testing", "e2e testing", "ci/cd", "deployment", "docker",
    "aws", "azure", "heroku", "vercel", "netlify", "firebase", "mongodb",
    "postgresql", "mysql", "redis", "authentication", "authorization", "oauth",
    "jwt", "session management", "security", "ssl", "https", "seo", "performance",
    "optimization", "lighthouse", "accessibility", "wcag", "pwa", "progressive web app"
]


def get_keywords_for_role(role):
    """
    Get the keyword set for a specific job role.
    
    Args:
        role (str): The job role (e.g., "software engineer", "data science", "web developer")
        
    Returns:
        list: List of keywords for the specified role
    """
    role_lower = role.lower()
    
    if "software" in role_lower and "engineer" in role_lower:
        return software_engineer_keywords
    elif "data" in role_lower and "science" in role_lower:
        return data_science_keywords
    elif "web" in role_lower and "developer" in role_lower:
        return web_developer_keywords
    else:
        # Default: return all keywords combined
        return list(set(software_engineer_keywords + data_science_keywords + web_developer_keywords))


def analyze_keywords(text, role):
    """
    Analyze the presence of ATS keywords in the resume text for a specific role.
    
    Args:
        text (str): The resume text to analyze
        role (str): The target job role
        
    Returns:
        dict: Dictionary containing:
            - found_keywords: List of keywords found in the text
            - missing_keywords: List of important keywords not found
            - keyword_count: Number of unique keywords found
            - total_keywords: Total number of keywords for the role
            - keyword_score: Percentage of keywords found (0-100)
    """
    if not text:
        return {
            "found_keywords": [],
            "missing_keywords": [],
            "keyword_count": 0,
            "total_keywords": 0,
            "keyword_score": 0
        }
    
    keywords = get_keywords_for_role(role)
    text_lower = text.lower()
    
    found_keywords = []
    missing_keywords = []
    
    for keyword in keywords:
        # Check if keyword appears in text (as whole word or part of phrase)
        if keyword.lower() in text_lower:
            found_keywords.append(keyword)
        else:
            missing_keywords.append(keyword)
    
    total_keywords = len(keywords)
    keyword_count = len(found_keywords)
    keyword_score = (keyword_count / total_keywords * 100) if total_keywords > 0 else 0
    
    # Sort missing keywords by importance (you could add a priority system here)
    # For now, just return top 20 missing keywords
    missing_keywords = missing_keywords[:20]
    
    return {
        "found_keywords": found_keywords,
        "missing_keywords": missing_keywords,
        "keyword_count": keyword_count,
        "total_keywords": total_keywords,
        "keyword_score": round(keyword_score, 2)
    }

