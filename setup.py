"""
setup.py
--------
One-time setup script.
Run this FIRST before main.py to install all dependencies and download models.

Usage:
    python setup.py
"""

import subprocess
import sys
import os


def run(cmd, desc=""):
    print(f"\n[setup] {desc or cmd}")
    result = subprocess.run(cmd, shell=True, capture_output=False)
    if result.returncode != 0:
        print(f"[setup] WARNING: command returned non-zero exit code: {result.returncode}")
    return result.returncode == 0


def main():
    print("="*60)
    print("  SETTING UP E-COMMERCE REVIEW INTELLIGENCE SYSTEM")
    print("="*60)

    # Install Python packages
    run(f"{sys.executable} -m pip install -r requirements.txt --quiet",
        "Installing Python packages from requirements.txt...")

    # Download NLTK data
    print("\n[setup] Downloading NLTK data...")
    import nltk
    for resource in ["punkt", "punkt_tab", "stopwords", "vader_lexicon", "averaged_perceptron_tagger"]:
        try:
            nltk.download(resource, quiet=True)
            print(f"  ✓ {resource}")
        except Exception as e:
            print(f"  ✗ {resource}: {e}")

    # Download SpaCy model
    run(f"{sys.executable} -m spacy download en_core_web_sm",
        "Downloading SpaCy en_core_web_sm model...")

    # Create directories
    for d in ["data", "models", "outputs"]:
        os.makedirs(d, exist_ok=True)
        print(f"[setup] Directory ready: {d}/")

    print("\n" + "="*60)
    print("  SETUP COMPLETE — run: python main.py")
    print("="*60 + "\n")


if __name__ == "__main__":
    main()
