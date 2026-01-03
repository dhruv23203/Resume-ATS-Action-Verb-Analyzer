"""
Suggestions Engine Module
Provides actionable suggestions for improving resume quality.
"""

from typing import Dict, List
from .verbs import find_weak_verbs, get_verb_suggestions
from .ats_keywords import analyze_keywords, get_keywords_for_role
from .analyzer import check_clarity, detect_passive_voice


def suggest_verb_replacements(text):
    """
    Suggest replacements for weak verbs found in the text.
    
    Args:
        text (str): The resume text to analyze
        
    Returns:
        list: List of suggestions with weak verb and recommended replacements
    """
    weak_verbs = find_weak_verbs(text)
    suggestions = []
    
    for verb in weak_verbs:
        replacements = get_verb_suggestions(verb)
        suggestions.append({
            "weak_verb": verb,
            "suggested_replacements": replacements,
            "example": f"Replace '{verb}' with: {', '.join(replacements[:3])}"
        })
    
    return suggestions


def suggest_keyword_additions(text, role):
    """
    Suggest important keywords that are missing from the resume.
    
    Args:
        text (str): The resume text to analyze
        role (str): The target job role
        
    Returns:
        list: List of suggested keywords to add
    """
    keyword_analysis = analyze_keywords(text, role)
    missing_keywords = keyword_analysis.get("missing_keywords", [])
    
    # Prioritize top missing keywords
    suggestions = []
    for keyword in missing_keywords[:10]:  # Top 10 missing keywords
        suggestions.append({
            "keyword": keyword,
            "suggestion": f"Consider adding '{keyword}' to your resume if relevant to your experience",
            "context": f"'{keyword}' is commonly found in {role} job descriptions"
        })
    
    return suggestions


def suggest_metric_additions(text):
    """
    Suggest adding metrics and quantifiable achievements.
    
    Args:
        text (str): The resume text to analyze
        
    Returns:
        list: List of suggestions for adding metrics
    """
    clarity = check_clarity(text)
    suggestions = []
    
    if not clarity["has_numbers"]:
        suggestions.append({
            "type": "numbers",
            "suggestion": "Add specific numbers to quantify your achievements",
            "examples": [
                "Managed a team of 5 developers",
                "Increased revenue by 25%",
                "Reduced processing time by 50%"
            ]
        })
    
    if not clarity["has_metrics"]:
        suggestions.append({
            "type": "metrics",
            "suggestion": "Include metrics and measurable outcomes",
            "examples": [
                "Improved system performance by 40%",
                "Saved $100K annually through optimization",
                "Reduced error rate from 5% to 0.5%"
            ]
        })
    
    if not clarity["has_impact"]:
        suggestions.append({
            "type": "impact",
            "suggestion": "Use stronger impact verbs to describe achievements",
            "examples": [
                "Achieved 99.9% uptime",
                "Delivered 3 major features ahead of schedule",
                "Generated $500K in new revenue"
            ]
        })
    
    return suggestions


def suggest_passive_voice_fixes(text):
    """
    Suggest fixes for passive voice constructions.
    
    Args:
        text (str): The resume text to analyze
        
    Returns:
        list: List of suggestions for fixing passive voice
    """
    passive_voice = detect_passive_voice(text)
    suggestions = []
    
    if passive_voice["passive_voice_count"] > 0:
        suggestions.append({
            "type": "passive_voice",
            "count": passive_voice["passive_voice_count"],
            "suggestion": "Convert passive voice to active voice for stronger impact",
            "examples": [
                "Instead of: 'The system was improved by me'",
                "Write: 'I improved the system'",
                "Instead of: 'Results were achieved'",
                "Write: 'I achieved results'"
            ],
            "problematic_sentences": passive_voice["passive_voice_sentences"][:5]
        })
    
    return suggestions


def generate_all_suggestions(text, role="software engineer"):
    """
    Generate all suggestions for improving the resume.
    
    Args:
        text (str): The resume text to analyze
        role (str): The target job role
        
    Returns:
        dict: Dictionary containing all suggestions organized by category
    """
    if not text:
        return {
            "error": "No text provided for suggestions"
        }
    
    return {
        "verb_replacements": suggest_verb_replacements(text),
        "keyword_additions": suggest_keyword_additions(text, role),
        "metric_additions": suggest_metric_additions(text),
        "passive_voice_fixes": suggest_passive_voice_fixes(text),
        "summary": {
            "total_suggestions": (
                len(suggest_verb_replacements(text)) +
                len(suggest_keyword_additions(text, role)) +
                len(suggest_metric_additions(text)) +
                len(suggest_passive_voice_fixes(text))
            )
        }
    }


def get_rewrite_suggestions(text, weak_verb):
    """
    Get specific rewrite suggestions for sentences containing weak verbs.
    
    Args:
        text (str): The resume text
        weak_verb (str): The weak verb to replace
        
    Returns:
        list: List of rewrite suggestions
    """
    suggestions = get_verb_suggestions(weak_verb)
    rewrites = []
    
    # Find sentences containing the weak verb
    sentences = text.split('.')
    for sentence in sentences:
        if weak_verb.lower() in sentence.lower():
            for replacement in suggestions[:2]:  # Top 2 replacements
                # Simple replacement (could be improved with NLP)
                rewritten = sentence.replace(weak_verb, replacement, 1)
                rewrites.append({
                    "original": sentence.strip(),
                    "suggested": rewritten.strip(),
                    "replacement_verb": replacement
                })
            break  # Only show first match
    
    return rewrites

