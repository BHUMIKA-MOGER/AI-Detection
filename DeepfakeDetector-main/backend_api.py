from flask import Flask, request, jsonify
from flask_cors import CORS
from PIL import Image
import torch
from torchvision import transforms
from torchvision.models import efficientnet_b0

app = Flask(__name__)
CORS(app)

# -------------------------------
# Load Model
# -------------------------------
model = efficientnet_b0()
model.classifier[1] = torch.nn.Linear(model.classifier[1].in_features, 2)

model.load_state_dict(torch.load("models/best_model-v3.pt", map_location="cpu"))
model.eval()

# -------------------------------
# Preprocessing (SAME AS TRAINING)
# -------------------------------
preprocess = transforms.Compose([
    transforms.Resize((224, 224)),
    transforms.ToTensor(),
    transforms.Normalize(
        mean=[0.485, 0.456, 0.406],
        std=[0.229, 0.224, 0.225]
    )
])

# -------------------------------
# Home Route
# -------------------------------
@app.route("/")
def home():
    return "Backend is running 🚀"

# -------------------------------
# Prediction Route
# -------------------------------
@app.route("/predict", methods=["POST"])
def predict():
    try:
        file = request.files["file"]
        img = Image.open(file).convert("RGB")

        tensor = preprocess(img).unsqueeze(0)

        with torch.no_grad():
            out = model(tensor)
            probs = torch.softmax(out, dim=1)[0]

        # 🔥 CORRECT WAY (no confusion)
        label_idx = torch.argmax(probs).item()
        confidence = probs[label_idx].item() * 100

        # ⚠️ IMPORTANT: Adjust mapping if needed
        # Default assumption:
        # 0 = Real, 1 = Deepfake
        if label_idx == 0:
            label = "Real"
        else:
            label = "Deepfake"

        # Debug (optional - remove later)
        print("PROBS:", probs)
        print("Predicted Index:", label_idx)

        return jsonify({
            "label": label.strip(),
            "confidence": f"{confidence:.2f}%"
        })

    except Exception as e:
        return jsonify({
            "error": str(e)
        })

# -------------------------------
# Run Server
# -------------------------------
if __name__ == "__main__":
    app.run(port=5000, debug=True)