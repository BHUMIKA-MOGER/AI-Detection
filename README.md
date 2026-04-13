# 🧠 AI Detection System

## 📌 Overview
This project is a complete AI detection system that identifies whether content is AI-generated or human-created. It supports **text, image, and video detection**, along with **sentiment analysis** for text.

The system is designed as a **full-stack application** with machine learning models, backend API, and a Chrome extension for real-time detection.

---

## 🚀 Features

- 📝 **Text AI Detection**
  - Classifies text as AI-generated or human-written
  - Uses BERT model

- 😊 **Sentiment Analysis**
  - Detects positive or negative sentiment
  - Uses DistilBERT

- 🖼️ **Image Deepfake Detection**
  - Classifies images as real or fake
  - Uses EfficientNet

- 🎥 **Video Deepfake Detection**
  - Extracts frames and analyzes them
  - Uses EfficientNet

- 🌐 **Chrome Extension**
  - Select area on webpage
  - Real-time detection
  - Floating result display

---

## 🧠 Models Used

| Task | Model |
|------|------|
| Text Detection | BERT |
| Sentiment Analysis | DistilBERT |
| Image/Video Detection | EfficientNet |

---

## ⚙️ Tech Stack

- Python
- PyTorch
- HuggingFace Transformers
- Flask (Backend API)
- HTML, CSS, JavaScript (Frontend)
- Chrome Extension APIs

---

## 🏗️ System Architecture
```
User Input→ Chrome Extension / UI → Backend API → ML Model → Prediction → Display Result
```

---

## 📂 Project Structure
```
AI Detection/
│
├── bert_model_org/ # BERT model for text detection
├── sentiment/ # DistilBERT for sentiment analysis
├── DeepfakeDetector-main/ # Image & video detection
├── extension/ # Chrome extension files
├── app.py # Flask backend
├── requirements.txt
└── README.md
```

---

## 🔄 Workflow

1. User inputs text/image/video
2. Data is sent to backend API
3. Preprocessing is applied
4. Model performs prediction
5. Result is returned and displayed

---

## 🧪 Model Training

- Data preprocessing and cleaning
- Group-based splitting to avoid data leakage
- Tokenization using BERT tokenizer
- Training using:
  - CrossEntropyLoss
  - AdamW optimizer
  - Learning rate scheduler

---

## 📊 Evaluation

- Accuracy
- Precision
- Recall
- F1-score

---

## 🌐 Deployment

### Local Deployment

```bash
python app.py
```
Access at:
http://127.0.0.1:5000

---

### Chrome Extension
- Load extension in developer mode
- Click Scan Screen
- Select area
- View prediction overlay
---
### ✨ Unique Features
- Multi-modal detection (text, image, video)
- Real-time browser integration
- Floating prediction UI
- Data leakage prevention using group splitting
- Full-stack implementation
---
### 🧠 Key Concepts
- Transformer models (BERT, DistilBERT)
- Deep learning (EfficientNet)
- Tokenization and embeddings
- Backpropagation and optimization
- REST API integration
---
