# RizzCheck AI — The Text-Message & DM Tone Coach

**Course:** ITAI 2372 — Artificial Intelligence & Language  
**Author:** Cristal Williams  
**GitHub Repository:** https://github.com/LATSIRC19/RizzCheck-AI

## Project Overview
RizzCheck AI is an interactive Natural Language Processing (NLP) web application that analyzes draft text messages and DMs before a user hits send. By combining supervised machine learning tone classification, VADER sentiment and punctuation pragmatics analysis, cosine similarity matching, and multi-style text rewriting, RizzCheck AI prevents awkward miscommunications in a fun, Gen Z-friendly way.

## Features
- **Pragmatics & Vibe Classifier:** Classifies messages into 5 conversational tones (*Dry / Left-on-Read Energy*, *Passive-Aggressive*, *Overly Eager*, *Wholesome & Supportive*, and *Chaotic & Unhinged*) using TF-IDF n-grams and Logistic Regression.
- **Punctuation & Slang Cue Detector:** Identifies how trailing periods (`"Sure."`), repeated punctuation (`"!!"`), ALL-CAPS, and Gen Z slang shift emotional perception and VADER sentiment polarity.
- **3-Style NLP Rewriter:** Instantly transforms any draft message into *Chill & Confident*, *Polite & Professional*, and *Dramatic Shakespearean* alternatives.
- **Interactive Gradio UI:** Real-time browser interface with one-click example prompts.

## Technologies Used
- **Python 3.10+**, **Scikit-Learn**, **NLTK (VADER)**, **Gradio**, **Pytest**

## Setup Instructions
```bash
git clone [https://github.com/LATSIRC19/RizzCheck-AI.git](https://github.com/LATSIRC19/RizzCheck-AI.git)
cd RizzCheck-AI
pip install -r requirements.txt
pytest tests/ -v
python app.py
