from pathlib import Path
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import joblib
from pydantic import BaseModel

app = FastAPI(title="Cyber Threat Detector API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# تحميل نموذج التصيد والمحوّل
model = joblib.load("phishing_model.pkl")
vectorizer = joblib.load("tfidf_vectorizer.pkl")


# تحميل الـ wordlist مرة واحدة عند الإقلاع
def load_wordlist(file_path: str) -> set[str]:
  path = Path(file_path)
  if not path.exists():
    return set()
  with path.open("r", encoding="utf-8", errors="ignore") as f:
    return {line.strip().lower() for line in f if line.strip()}


WORDLIST = load_wordlist("rockyou.txt")


class MessageRequest(BaseModel):
  message: str


class PasswordRequest(BaseModel):
  password: str


@app.post("/analyze")
def analyze_message(req: MessageRequest):
  text_clean = req.message.strip()
  if not text_clean:
    return {"error": "Le message est vide."}

  vec = vectorizer.transform([text_clean])
  pred = int(model.predict(vec)[0])
  probs = model.predict_proba(vec)[0]
  confidence = round(float(max(probs)) * 100, 2)

  return {
      "is_phishing": bool(pred == 1),
      "label": "Phishing / Scam" if pred == 1 else "Safe",
      "confidence": confidence,
  }


@app.post("/check-password")
def check_password(req: PasswordRequest):
  pwd = req.password
  in_wordlist = pwd.lower() in WORDLIST if WORDLIST else False

  return {
      "in_wordlist": in_wordlist,
      "wordlist_loaded": len(WORDLIST) > 0,
      "wordlist_size": len(WORDLIST),
  }