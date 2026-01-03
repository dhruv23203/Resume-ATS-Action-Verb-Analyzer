"""
FastAPI Server for Resume ATS & Action Verb Analyzer
Provides REST API endpoints for resume analysis.
"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional
from src.analyzer import generate_report
from src.suggestions import generate_all_suggestions

# Initialize FastAPI app
app = FastAPI(
    title="Resume ATS & Action Verb Analyzer API",
    description="API for analyzing resumes for ATS compatibility and action verb quality",
    version="1.0.0"
)

# Enable CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Request/Response models
class AnalyzeRequest(BaseModel):
    text: str
    role: Optional[str] = "software engineer"


class AnalyzeResponse(BaseModel):
    success: bool
    report: dict
    suggestions: dict


@app.get("/")
async def root():
    """Root endpoint with API information."""
    return {
        "message": "Resume ATS & Action Verb Analyzer API",
        "version": "1.0.0",
        "endpoints": {
            "/analyze": "POST - Analyze resume text",
            "/health": "GET - Health check"
        }
    }


@app.get("/health")
async def health_check():
    """Health check endpoint."""
    return {"status": "healthy"}


@app.post("/analyze", response_model=AnalyzeResponse)
async def analyze_resume(request: AnalyzeRequest):
    """
    Analyze resume text for ATS compatibility and action verb quality.
    
    Args:
        request: AnalyzeRequest containing text and optional role
        
    Returns:
        AnalyzeResponse with analysis report and suggestions
    """
    try:
        if not request.text or not request.text.strip():
            raise HTTPException(status_code=400, detail="Text field cannot be empty")
        
        # Generate report
        report = generate_report(request.text, request.role)
        
        # Generate suggestions
        suggestions = generate_all_suggestions(request.text, request.role)
        
        return AnalyzeResponse(
            success=True,
            report=report,
            suggestions=suggestions
        )
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error analyzing resume: {str(e)}")


@app.get("/roles")
async def get_roles():
    """Get list of supported job roles."""
    return {
        "roles": [
            "software engineer",
            "data science",
            "web developer"
        ]
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)

