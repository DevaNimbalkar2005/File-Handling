class Classifier:

    def classify(self, text):
        text = text.lower()

        if "error" in text:
            return "Log File"
        elif "def " in text or "class " in text:
            return "Python Code"
        elif "<html>" in text:
            return "HTML File"
        elif "," in text:
            return "CSV/Data File"
        else:
            return "General Text"