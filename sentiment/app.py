from flask import Flask, request, jsonify
from transformers import pipeline, AutoTokenizer, AutoModelForSequenceClassification
from flask_cors import CORS
import torch
import os

app = Flask(__name__)
CORS(app)

def fix_negation(text, sentiment):
    text_lower = text.lower()
    
    if "not good" in text_lower or "not nice" in text_lower:
        return "NEGATIVE"
    
    if "not bad" in text_lower:
        return "POSITIVE"
    
    return sentiment
# =========================
# 1️⃣ Sentiment model
# =========================
sentiment_model = pipeline(
    "text-classification",
    model="distilbert-base-uncased-finetuned-sst-2-english"
)

# =========================
# 2️⃣ YOUR AI Detection Model
# =========================

# Path to your trained model
# 🔹 YOUR AI Detection Model
model_path = r"C:\Users\bhumi\mini\AI Detection\bert_model_org"

tokenizer = AutoTokenizer.from_pretrained(model_path, local_files_only=True,trust_remote_code=True)
model = AutoModelForSequenceClassification.from_pretrained(model_path, local_files_only=True,trust_remote_code=True)

def detect_ai(text):
    inputs = tokenizer(
        text,
        truncation=True,
        padding=True,
        max_length=512,
        return_tensors="pt"
    )
    
    with torch.no_grad():
        outputs = model(**inputs)
    
    probs = torch.softmax(outputs.logits, dim=1)[0]

    # ⚠️ IMPORTANT: label mapping
    # Assuming:
    # 0 → HUMAN
    # 1 → AI
    if probs[1] > probs[0]:
        label = "AI"
        score = probs[1].item()
    else:
        label = "HUMAN"
        score = probs[0].item()

    return label, score


# =========================
# 3️⃣ API
# =========================
@app.route("/predict", methods=["POST"])
def predict():
    data = request.json
    text = data.get("text", "")

    # Sentiment
    sent = sentiment_model(text, truncation=True, max_length=512)[0]
    # AI Detection
    ai_label, ai_score = detect_ai(text)

    return jsonify({
        "sentiment": sent["label"],
        "sent_score": float(sent["score"]),
        "ai_label": ai_label,
        "ai_score": float(ai_score)
    })


@app.route("/")
def home():
    return "Server running 🚀"


# =========================
# RUN
# =========================
if __name__ == "__main__":
    app.run(port=5001)