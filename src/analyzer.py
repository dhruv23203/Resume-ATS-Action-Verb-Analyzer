"""
Main Analyzer Module
Contains functions for comprehensive resume analysis including readability,
passive voice detection, structure analysis, and overall scoring.
"""

import re
import textstat
from typing import Dict, List
from .verbs import find_strong_verbs, find_weak_verbs
from .ats_keywords import analyze_keywords


def compute_readability(text):
    """
    Compute readability metrics for the resume text.
    
    Args:
        text (str): The resume text to analyze
        
    Returns:
        dict: Dictionary containing various readability metrics
    """
    if not text:
        return {
            "flesch_reading_ease": 0,
            "flesch_kincaid_grade": 0,
            "smog_index": 0,
            "avg_sentence_length": 0,
            "avg_syllables_per_word": 0,
            "readability_score": 0
        }
    
    try:
        flesch_reading_ease = textstat.flesch_reading_ease(text)
        flesch_kincaid_grade = textstat.flesch_kincaid_grade(text)
        smog_index = textstat.smog_index(text)
        
        # Calculate average sentence length
        sentences = textstat.sentence_count(text)
        words = textstat.lexicon_count(text)
        avg_sentence_length = words / sentences if sentences > 0 else 0
        
        # Calculate average syllables per word
        syllables = textstat.syllable_count(text)
        avg_syllables_per_word = syllables / words if words > 0 else 0
        
        # Normalize readability score (0-100, higher is better)
        # Flesch Reading Ease is already 0-100, but we want to normalize it
        # For resumes, we want scores between 60-80 (college level)
        readability_score = min(100, max(0, flesch_reading_ease))
        
        return {
            "flesch_reading_ease": round(flesch_reading_ease, 2),
            "flesch_kincaid_grade": round(flesch_kincaid_grade, 2),
            "smog_index": round(smog_index, 2),
            "avg_sentence_length": round(avg_sentence_length, 2),
            "avg_syllables_per_word": round(avg_syllables_per_word, 2),
            "readability_score": round(readability_score, 2)
        }
    except Exception as e:
        return {
            "flesch_reading_ease": 0,
            "flesch_kincaid_grade": 0,
            "smog_index": 0,
            "avg_sentence_length": 0,
            "avg_syllables_per_word": 0,
            "readability_score": 0,
            "error": str(e)
        }


def detect_passive_voice(text):
    """
    Detect passive voice constructions in the text.
    
    Args:
        text (str): The resume text to analyze
        
    Returns:
        dict: Dictionary containing passive voice detection results
    """
    if not text:
        return {
            "passive_voice_count": 0,
            "passive_voice_sentences": [],
            "passive_voice_score": 100
        }
    
    # Common passive voice patterns
    passive_patterns = [
        r'\b(was|were|is|are|been|being)\s+\w+ed\b',  # was/were + past participle
        r'\b(was|were|is|are|been|being)\s+\w+en\b',  # was/were + past participle (en form)
        r'\b(get|got|gets)\s+\w+ed\b',  # get/got + past participle
    ]
    
    sentences = re.split(r'[.!?]+', text)
    passive_sentences = []
    
    for sentence in sentences:
        sentence = sentence.strip()
        if not sentence:
            continue
            
        for pattern in passive_patterns:
            if re.search(pattern, sentence, re.IGNORECASE):
                passive_sentences.append(sentence)
                break
    
    total_sentences = len([s for s in sentences if s.strip()])
    passive_count = len(passive_sentences)
    
    # Calculate score (lower passive voice is better)
    if total_sentences > 0:
        passive_percentage = (passive_count / total_sentences) * 100
        passive_voice_score = max(0, 100 - (passive_percentage * 2))  # Penalize heavily
    else:
        passive_voice_score = 100
    
    return {
        "passive_voice_count": passive_count,
        "passive_voice_sentences": passive_sentences[:10],  # Limit to first 10
        "passive_voice_score": round(passive_voice_score, 2)
    }


def analyze_structure(text):
    """
    Analyze the structure and formatting of the resume text.
    
    Args:
        text (str): The resume text to analyze
        
    Returns:
        dict: Dictionary containing structure analysis results
    """
    if not text:
        return {
            "has_contact_info": False,
            "has_education": False,
            "has_experience": False,
            "has_skills": False,
            "section_count": 0,
            "word_count": 0,
            "bullet_points": 0,
            "structure_score": 0
        }
    
    text_lower = text.lower()
    
    # Check for common resume sections
    has_contact_info = any(keyword in text_lower for keyword in [
        "email", "phone", "address", "linkedin", "github", "portfolio"
    ])
    
    has_education = any(keyword in text_lower for keyword in [
        "education", "degree", "university", "college", "bachelor", "master", "phd"
    ])
    
    has_experience = any(keyword in text_lower for keyword in [
        "experience", "employment", "work history", "career", "position", "role"
    ])
    
    has_skills = any(keyword in text_lower for keyword in [
        "skills", "technical skills", "competencies", "proficiencies"
    ])
    
    # Count sections (lines that might be section headers)
    lines = text.split('\n')
    section_indicators = ["experience", "education", "skills", "projects", "achievements", "summary"]
    section_count = sum(1 for line in lines if any(indicator in line.lower() for indicator in section_indicators))
    
    # Count bullet points
    bullet_points = text.count('•') + text.count('-') + text.count('*')
    
    # Count words
    word_count = len(text.split())
    
    # Calculate structure score
    structure_score = 0
    if has_contact_info:
        structure_score += 20
    if has_education:
        structure_score += 20
    if has_experience:
        structure_score += 30
    if has_skills:
        structure_score += 20
    if bullet_points > 5:
        structure_score += 10
    
    return {
        "has_contact_info": has_contact_info,
        "has_education": has_education,
        "has_experience": has_experience,
        "has_skills": has_skills,
        "section_count": section_count,
        "word_count": word_count,
        "bullet_points": bullet_points,
        "structure_score": min(100, structure_score)
    }


def check_clarity(text):
    """
    Check for clarity issues in the resume text.
    
    Args:
        text (str): The resume text to analyze
        
    Returns:
        dict: Dictionary containing clarity check results
    """
    if not text:
        return {
            "has_numbers": False,
            "has_metrics": False,
            "has_impact": False,
            "clarity_score": 0
        }
    
    # Check for numbers/metrics
    has_numbers = bool(re.search(r'\d+', text))
    
    # Check for common metric indicators
    metric_patterns = [
        r'\d+%',  # percentages
        r'\$\d+',  # dollar amounts
        r'\d+\s*(million|billion|thousand|k|m)',  # large numbers
        r'increased|decreased|improved|reduced|saved|generated',
        r'by\s+\d+',  # "by 20%", "by $100k"
    ]
    
    has_metrics = any(re.search(pattern, text, re.IGNORECASE) for pattern in metric_patterns)
    
    # Check for impact words
    impact_words = [
        "achieved", "delivered", "improved", "increased", "reduced", "saved",
        "generated", "boosted", "enhanced", "optimized", "streamlined"
    ]
    has_impact = any(word in text.lower() for word in impact_words)
    
    # Calculate clarity score
    clarity_score = 0
    if has_numbers:
        clarity_score += 30
    if has_metrics:
        clarity_score += 40
    if has_impact:
        clarity_score += 30
    
    return {
        "has_numbers": has_numbers,
        "has_metrics": has_metrics,
        "has_impact": has_impact,
        "clarity_score": clarity_score
    }


def generate_report(text, role="software engineer"):
    """
    Generate a comprehensive analysis report for the resume.
    
    Args:
        text (str): The resume text to analyze
        role (str): The target job role
        
    Returns:
        dict: Complete analysis report with scores and recommendations
    """
    if not text:
        return {
            "error": "No text provided for analysis"
        }
    
    # Perform all analyses
    readability = compute_readability(text)
    passive_voice = detect_passive_voice(text)
    structure = analyze_structure(text)
    clarity = check_clarity(text)
    
    # Action verb analysis
    strong_verbs = find_strong_verbs(text)
    weak_verbs = find_weak_verbs(text)
    
    # Calculate action verb score
    total_verb_mentions = len(strong_verbs) + len(weak_verbs)
    if total_verb_mentions > 0:
        action_verb_score = (len(strong_verbs) / total_verb_mentions) * 100
    else:
        action_verb_score = 0
    
    # ATS keyword analysis
    keyword_analysis = analyze_keywords(text, role)
    
    # Calculate overall ATS score
    # 40% ATS keywords, 30% action verb quality, 20% readability, 10% clarity
    ats_score = (
        keyword_analysis["keyword_score"] * 0.40 +
        action_verb_score * 0.30 +
        readability["readability_score"] * 0.20 +
        clarity["clarity_score"] * 0.10
    )
    
    # Normalize to 0-100
    ats_score = min(100, max(0, ats_score))
    
    return {
        "overall_ats_score": round(ats_score, 2),
        "keyword_analysis": keyword_analysis,
        "action_verbs": {
            "strong_verbs": strong_verbs,
            "weak_verbs": weak_verbs,
            "action_verb_score": round(action_verb_score, 2)
        },
        "readability": readability,
        "passive_voice": passive_voice,
        "structure": structure,
        "clarity": clarity,
        "role": role,
        "word_count": structure["word_count"]
    }

