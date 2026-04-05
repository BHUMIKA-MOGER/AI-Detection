from flask import Flask, request, jsonify
import torch
from PIL import Image
from torchvision import transforms
from torchvision.models import efficientnet_b0
from flask_cors import CORS
import cv2
import numpy as np
import os
from flask import send_from_directory
import pillow_avif
app = Flask(__name__)
CORS(app)

# Load model
model = efficientnet_b0()
model.classifier[1] = torch.nn.Linear(model.classifier[1].in_features, 2)
model.load_state_dict(torch.load("models/best_model-v3.pt", map_location="cpu"))
model.eval()

# ✅ SAME preprocessing (IMPORTANT)
preprocess = transforms.Compose([
    transforms.Resize((224, 224)),
    transforms.ToTensor(),
    transforms.Normalize(
        mean=[0.485, 0.456, 0.406],
        std=[0.229, 0.224, 0.225]
    )
])
app.config['MAX_CONTENT_LENGTH'] = 200 * 1024 * 1024  # 200MB
@app.route("/")
def serve_html():
    return send_from_directory('.', 'index.html')

@app.route("/predict", methods=["POST"])
def predict():
    try:
        file = request.files.get("file")

        if file is None:
            return jsonify({"error": "No file received"})

        filename = file.filename.lower()
        print("🔥 Received:", filename)

        # ================= IMAGE =================
        if filename.endswith((".jpg", ".jpeg", ".png", ".avif")):
            img = Image.open(file).convert("RGB")

            tensor = preprocess(img).unsqueeze(0)

            with torch.no_grad():
                out = model(tensor)
                probs = torch.softmax(out, dim=1)[0]
                conf, pred = torch.max(probs, dim=0)

            label = " Real" if pred.item() == 0 else " Deepfake"
            confidence = conf.item() * 100

        # ================= VIDEO =================
        elif filename.endswith((".mp4", ".mov", ".avi")):

            temp_path = "temp_video.mp4"
            file.save(temp_path)

            cap = cv2.VideoCapture(temp_path)

            if not cap.isOpened():
                return jsonify({"error": "Video open failed"})

            ret, frame = cap.read()
            cap.release()

            if not ret:
                return jsonify({"error": "Frame read failed"})

            frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            img = Image.fromarray(frame)

            tensor = preprocess(img).unsqueeze(0)

            with torch.no_grad():
                out = model(tensor)
                probs = torch.softmax(out, dim=1)[0]
                conf, pred = torch.max(probs, dim=0)

            label = " Real " if pred.item() == 0 else " Deepfake "
            confidence = conf.item() * 100

            os.remove(temp_path)

        else:
            return jsonify({"error": "Unsupported file type"})

        return jsonify({
            "prediction": label,
            "confidence": round(confidence, 2)
        })

    except Exception as e:
        print("❌ ERROR:", str(e))
        return jsonify({"error": str(e)})

app.run(port=8000)