from DAIGT import DAIGT

def init_api():
    return DAIGT()

def detect_text(text, daigt):
    result = daigt.detect_text(text)

    label = result['label']
    score = result['score']

    return f"Sentiment: {label} (Confidence: {score:.2f})"