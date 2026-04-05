from transformers import pipeline

class DAIGT:
    def __init__(self):
        self.classifier = pipeline(
            "text-classification",
            model="distilbert-base-uncased-finetuned-sst-2-english"
        )

    def detect_text(self, text):
        result = self.classifier(text)[0]
        return result