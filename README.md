# Cyber Awareness Game

A web-based cybersecurity awareness and training game built with **FastAPI**, **Scikit-Learn**, and an interactive **French** browser interface. Players practice spotting phishing messages using a trained machine learning model, auditing password strength against leaked wordlists (`rockyou.txt`), and responding to multi-step social engineering scenarios.

## Features

- **Phishing Detection Challenge (`/analyze`):** Analyzes incoming messages via a FastAPI backend powered by a serialized Scikit-Learn model (`phishing_model.pkl`) and TF-IDF vectorizer (`tfidf_vectorizer.pkl`), rewarding safe decisions and tracking score and streak.
- **Password Strength & Wordlist Audit (`/check-password`):** Evaluates passwords against six criteria (length greater than or equal to 12, uppercase, lowercase, digits, special characters, and absence from `rockyou.txt`), with a local fallback list when offline or when `rockyou.txt` is absent.
- **Social Engineering Chat Simulator:** Interactive branching dialogues simulating pretexting and urgency traps (such as fake IT support and compromised peer accounts) with immediate security explanations.
  
## Quick Commands Reference

### 1. Local Setup & Run
```bash
# Clone the repository
git clone [https://github.com/rboumahdi94-dot/cyber-awareness-game.git](https://github.com/rboumahdi94-dot/cyber-awareness-game.git)
cd cyber-awareness-game

# Create & activate virtual environment (Windows PowerShell)
python -m venv .venv
.venv\Scripts\Activate.ps1

# Create & activate virtual environment (macOS / Linux)
python3 -m venv .venv
source .venv/bin/activate

# Install required packages
pip install -r requirements.txt

# Start the FastAPI server
uvicorn main:app --host 127.0.0.1 --port 8000 --reload
```
## Project Structure

```text
.
├── main.py                # FastAPI application and endpoints
├── index.html             # Frontend UI and game logic
├── phishing_model.pkl     # Trained ML classifier
├── tfidf_vectorizer.pkl   # Fitted TF-IDF vectorizer
├── requirements.txt       # Python dependencies
├── .gitignore             # Ignored files and large wordlists
└── README.md              # Project documentation
