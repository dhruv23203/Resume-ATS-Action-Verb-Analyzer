"""
Action Verb Analysis Module
Contains lists of strong and weak action verbs for resume analysis.
"""

# Strong action verbs that demonstrate impact and achievement
strong_action_verbs = [
    "achieved", "accelerated", "accomplished", "acquired", "advanced", "amplified",
    "architected", "automated", "boosted", "built", "catalyzed", "championed",
    "collaborated", "conceptualized", "constructed", "created", "delivered",
    "designed", "developed", "devised", "drove", "engineered", "enhanced",
    "established", "executed", "expanded", "generated", "implemented", "improved",
    "increased", "innovated", "integrated", "launched", "led", "managed",
    "optimized", "orchestrated", "pioneered", "produced", "reduced", "refined",
    "resolved", "revolutionized", "scaled", "secured", "spearheaded", "streamlined",
    "strengthened", "transformed", "upgraded", "validated", "verified", "won",
    "architected", "deployed", "migrated", "modernized", "restructured", "rebuilt",
    "debugged", "troubleshot", "configured", "customized", "maintained", "monitored",
    "analyzed", "assessed", "evaluated", "researched", "tested", "validated",
    "mentored", "trained", "coached", "guided", "facilitated", "presented",
    "negotiated", "coordinated", "organized", "planned", "strategized", "forecasted"
]

# Weak verbs that should be replaced with stronger alternatives
weak_verbs = [
    "worked", "did", "made", "got", "helped", "assisted", "supported", "used",
    "utilized", "handled", "dealt", "involved", "responsible", "tasked", "assigned",
    "participated", "contributed", "tried", "attempted", "sought", "aimed",
    "hoped", "wanted", "needed", "required", "ensured", "maintained", "kept",
    "watched", "looked", "saw", "noticed", "observed", "checked", "reviewed",
    "read", "wrote", "said", "told", "talked", "communicated", "contacted",
    "met", "attended", "went", "came", "started", "began", "continued", "kept"
]


def find_strong_verbs(text):
    """
    Find all strong action verbs in the given text.
    
    Args:
        text (str): The resume text to analyze
        
    Returns:
        list: List of strong action verbs found in the text
    """
    if not text:
        return []
    
    text_lower = text.lower()
    found_verbs = []
    
    for verb in strong_action_verbs:
        # Check for verb in various forms (with common endings)
        verb_forms = [
            verb,
            verb + "ed",
            verb + "ing",
            verb + "s",
            verb + "d" if not verb.endswith("e") else verb + "d"
        ]
        
        for form in verb_forms:
            if form in text_lower:
                if verb not in found_verbs:
                    found_verbs.append(verb)
                break
    
    return found_verbs


def find_weak_verbs(text):
    """
    Find all weak verbs in the given text.
    
    Args:
        text (str): The resume text to analyze
        
    Returns:
        list: List of weak verbs found in the text
    """
    if not text:
        return []
    
    text_lower = text.lower()
    found_verbs = []
    
    for verb in weak_verbs:
        # Check for verb in various forms
        verb_forms = [
            verb,
            verb + "ed",
            verb + "ing",
            verb + "s",
            verb + "d" if not verb.endswith("e") else verb + "d"
        ]
        
        for form in verb_forms:
            if form in text_lower:
                if verb not in found_verbs:
                    found_verbs.append(verb)
                break
    
    return found_verbs


def get_verb_suggestions(weak_verb):
    """
    Get suggestions for replacing a weak verb with strong alternatives.
    
    Args:
        weak_verb (str): The weak verb to replace
        
    Returns:
        list: List of suggested strong verb replacements
    """
    suggestions_map = {
        "worked": ["developed", "engineered", "built", "created", "implemented"],
        "did": ["executed", "performed", "accomplished", "delivered", "achieved"],
        "made": ["created", "built", "developed", "produced", "generated"],
        "got": ["acquired", "obtained", "secured", "achieved", "earned"],
        "helped": ["assisted", "supported", "facilitated", "enabled", "contributed"],
        "assisted": ["collaborated", "supported", "facilitated", "enabled"],
        "supported": ["enabled", "facilitated", "strengthened", "enhanced"],
        "used": ["utilized", "implemented", "leveraged", "applied", "deployed"],
        "utilized": ["implemented", "leveraged", "applied", "deployed", "integrated"],
        "handled": ["managed", "orchestrated", "coordinated", "executed"],
        "responsible": ["managed", "led", "orchestrated", "spearheaded"],
        "tasked": ["assigned", "charged", "entrusted"],
        "participated": ["contributed", "collaborated", "engaged", "involved"],
        "contributed": ["delivered", "produced", "generated", "achieved"],
        "tried": ["attempted", "pursued", "sought", "aimed"],
        "attempted": ["executed", "achieved", "accomplished", "delivered"],
        "reviewed": ["analyzed", "evaluated", "assessed", "examined"],
        "watched": ["monitored", "observed", "tracked", "supervised"],
        "kept": ["maintained", "preserved", "sustained", "upheld"],
        "started": ["initiated", "launched", "established", "pioneered"],
        "continued": ["maintained", "sustained", "persisted", "advanced"]
    }
    
    return suggestions_map.get(weak_verb.lower(), ["improved", "enhanced", "optimized"])

