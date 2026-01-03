"""
Setup script to download necessary NLP models and dependencies.
Run this script after installing requirements.txt
"""

import nltk
import subprocess
import sys

def download_nltk_data():
    """Download required NLTK data."""
    print("Downloading NLTK data...")
    try:
        nltk.download('punkt', quiet=True)
        nltk.download('stopwords', quiet=True)
        nltk.download('averaged_perceptron_tagger', quiet=True)
        print("✅ NLTK data downloaded successfully")
    except Exception as e:
        print(f"❌ Error downloading NLTK data: {e}")

def download_spacy_model():
    """Download spaCy English model."""
    print("Downloading spaCy English model...")
    try:
        subprocess.check_call([sys.executable, "-m", "spacy", "download", "en_core_web_sm"])
        print("✅ spaCy model downloaded successfully")
    except subprocess.CalledProcessError:
        print("⚠️  Could not download spaCy model. You may need to run manually:")
        print("   python -m spacy download en_core_web_sm")
    except Exception as e:
        print(f"❌ Error downloading spaCy model: {e}")

if __name__ == "__main__":
    print("Setting up Resume ATS & Action Verb Analyzer...")
    print("=" * 50)
    
    download_nltk_data()
    download_spacy_model()
    
    print("=" * 50)
    print("✅ Setup complete!")
    print("\nYou can now run the application:")
    print("  streamlit run app.py")
    print("\nOr start the API server:")
    print("  uvicorn api:app --reload")

