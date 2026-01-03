"""
Streamlit UI for Resume ATS & Action Verb Analyzer
"""

import streamlit as st
import json
from src.analyzer import generate_report
from src.suggestions import generate_all_suggestions, get_rewrite_suggestions
from src.verbs import find_weak_verbs

# Page configuration
st.set_page_config(
    page_title="Resume ATS & Action Verb Analyzer",
    page_icon="📄",
    layout="wide"
)

# Title and description
st.title("📄 Resume ATS & Action Verb Analyzer")
st.markdown("""
Analyze your resume for ATS (Applicant Tracking System) compatibility, action verb quality, 
readability, and get actionable suggestions for improvement.
""")

# Sidebar for job role selection
st.sidebar.header("Job Role Selection")
role = st.sidebar.selectbox(
    "Select Target Job Role",
    ["Software Engineer", "Data Science", "Web Developer"],
    index=0
)

# Main content area
col1, col2 = st.columns([1, 1])

with col1:
    st.subheader("📝 Paste Your Resume Text")
    resume_text = st.text_area(
        "Enter your resume content here:",
        height=400,
        placeholder="Paste your resume text here...\n\nExample:\nSoftware Engineer\n• Developed web applications using Python and React\n• Improved system performance by 40%\n• Led a team of 5 developers"
    )

with col2:
    st.subheader("📊 Analysis Results")
    
    if st.button("🔍 Analyze Resume", type="primary", use_container_width=True):
        if resume_text.strip():
            with st.spinner("Analyzing your resume..."):
                # Generate report
                report = generate_report(resume_text, role)
                suggestions = generate_all_suggestions(resume_text, role)
                
                # Store in session state
                st.session_state['report'] = report
                st.session_state['suggestions'] = suggestions
                
                st.success("Analysis complete!")
        else:
            st.warning("Please enter resume text to analyze.")

# Display results if available
if 'report' in st.session_state and 'suggestions' in st.session_state:
    report = st.session_state['report']
    suggestions = st.session_state['suggestions']
    
    st.divider()
    
    # Overall Score
    st.header("🎯 Overall ATS Score")
    score = report.get('overall_ats_score', 0)
    
    # Color code the score
    if score >= 80:
        color = "green"
    elif score >= 60:
        color = "orange"
    else:
        color = "red"
    
    st.metric("ATS Score", f"{score:.1f}/100", delta=None)
    st.progress(score / 100)
    
    # Detailed Analysis Tabs
    tab1, tab2, tab3, tab4, tab5 = st.tabs([
        "🔑 Keywords", "⚡ Action Verbs", "📖 Readability", "💡 Suggestions", "📋 Full Report"
    ])
    
    with tab1:
        st.subheader("ATS Keyword Analysis")
        keyword_analysis = report.get('keyword_analysis', {})
        
        col1, col2 = st.columns(2)
        with col1:
            st.metric("Keywords Found", keyword_analysis.get('keyword_count', 0))
            st.metric("Total Keywords", keyword_analysis.get('total_keywords', 0))
        with col2:
            st.metric("Keyword Score", f"{keyword_analysis.get('keyword_score', 0):.1f}%")
        
        if keyword_analysis.get('found_keywords'):
            st.success(f"✅ Found {len(keyword_analysis['found_keywords'])} keywords")
            with st.expander("View Found Keywords"):
                st.write(", ".join(keyword_analysis['found_keywords'][:50]))
        
        if keyword_analysis.get('missing_keywords'):
            st.warning(f"⚠️ Missing {len(keyword_analysis['missing_keywords'])} important keywords")
            with st.expander("View Missing Keywords"):
                st.write(", ".join(keyword_analysis['missing_keywords'][:20]))
    
    with tab2:
        st.subheader("Action Verb Analysis")
        action_verbs = report.get('action_verbs', {})
        
        col1, col2 = st.columns(2)
        with col1:
            st.metric("Strong Verbs", len(action_verbs.get('strong_verbs', [])))
            if action_verbs.get('strong_verbs'):
                with st.expander("View Strong Verbs"):
                    st.write(", ".join(action_verbs['strong_verbs'][:30]))
        
        with col2:
            st.metric("Weak Verbs", len(action_verbs.get('weak_verbs', [])))
            st.metric("Action Verb Score", f"{action_verbs.get('action_verb_score', 0):.1f}%")
            if action_verbs.get('weak_verbs'):
                st.warning("⚠️ Weak verbs found - consider replacing with stronger alternatives")
                with st.expander("View Weak Verbs"):
                    st.write(", ".join(action_verbs['weak_verbs']))
    
    with tab3:
        st.subheader("Readability Analysis")
        readability = report.get('readability', {})
        passive_voice = report.get('passive_voice', {})
        clarity = report.get('clarity', {})
        
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("Flesch Reading Ease", f"{readability.get('flesch_reading_ease', 0):.1f}")
            st.metric("Readability Score", f"{readability.get('readability_score', 0):.1f}/100")
        
        with col2:
            st.metric("Passive Voice Count", passive_voice.get('passive_voice_count', 0))
            st.metric("Passive Voice Score", f"{passive_voice.get('passive_voice_score', 0):.1f}/100")
        
        with col3:
            st.metric("Has Numbers", "✅" if clarity.get('has_numbers') else "❌")
            st.metric("Has Metrics", "✅" if clarity.get('has_metrics') else "❌")
            st.metric("Clarity Score", f"{clarity.get('clarity_score', 0)}/100")
        
        if readability.get('avg_sentence_length'):
            st.info(f"Average sentence length: {readability['avg_sentence_length']:.1f} words")
    
    with tab4:
        st.subheader("💡 Improvement Suggestions")
        
        # Verb Replacements
        if suggestions.get('verb_replacements'):
            st.markdown("### 🔄 Verb Replacements")
            for replacement in suggestions['verb_replacements'][:5]:
                st.write(f"**Replace '{replacement['weak_verb']}' with:**")
                st.write(f"→ {', '.join(replacement['suggested_replacements'][:3])}")
                st.write("")
        
        # Keyword Additions
        if suggestions.get('keyword_additions'):
            st.markdown("### 🔑 Missing Keywords")
            missing_keywords = [kw['keyword'] for kw in suggestions['keyword_additions'][:10]]
            st.write("Consider adding these keywords if relevant:")
            st.write(", ".join(missing_keywords))
        
        # Metric Additions
        if suggestions.get('metric_additions'):
            st.markdown("### 📊 Add Metrics & Numbers")
            for metric_suggestion in suggestions['metric_additions']:
                st.write(f"**{metric_suggestion['suggestion']}**")
                if 'examples' in metric_suggestion:
                    for example in metric_suggestion['examples']:
                        st.write(f"- {example}")
                st.write("")
        
        # Passive Voice Fixes
        if suggestions.get('passive_voice_fixes'):
            st.markdown("### 🗣️ Passive Voice Fixes")
            for fix in suggestions['passive_voice_fixes']:
                st.write(f"**Found {fix['count']} passive voice constructions**")
                if 'examples' in fix:
                    for example in fix['examples']:
                        st.write(f"- {example}")
        
        # Rewrite Suggestions
        st.markdown("### ✏️ Suggested Rewrites")
        weak_verbs_list = find_weak_verbs(resume_text)
        if weak_verbs_list:
            selected_verb = st.selectbox("Select a weak verb to see rewrite suggestions:", weak_verbs_list[:5])
            if selected_verb:
                rewrites = get_rewrite_suggestions(resume_text, selected_verb)
                for rewrite in rewrites:
                    st.write("**Original:**")
                    st.write(rewrite['original'])
                    st.write("**Suggested:**")
                    st.write(rewrite['suggested'])
                    st.write("")
    
    with tab5:
        st.subheader("📋 Full Analysis Report")
        st.json(report)
        
        st.subheader("💡 All Suggestions")
        st.json(suggestions)

# Footer
st.divider()
st.markdown("""
<div style='text-align: center; color: gray;'>
    <p>Resume ATS & Action Verb Analyzer | Built with Streamlit</p>
</div>
""", unsafe_allow_html=True)

