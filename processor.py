class Processor:

    def find_word(self, text, word):
        return text.lower().count(word.lower())

    def replace_word(self, text, old, new):
        return text.replace(old, new)

    def clean_text(self, text):
        return " ".join(text.split())

    def stats(self, text):
        words = len(text.split())
        chars = len(text)
        lines = len(text.splitlines())
        return words, chars, lines