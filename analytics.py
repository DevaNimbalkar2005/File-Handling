import matplotlib.pyplot as plt
from collections import Counter

class Analytics:

    def word_frequency(self, text, save_path=None, show=True):
        words = text.split()
        freq = Counter(words)

        common = freq.most_common(5)

        labels = [w for w, _ in common]
        values = [c for _, c in common]

        fig, ax = plt.subplots()
        ax.bar(labels, values)
        ax.set_title("Top 5 Word Frequency")
        ax.set_xlabel("Words")
        ax.set_ylabel("Count")

        if save_path:
            fig.savefig(save_path, bbox_inches='tight')
        if show:
            plt.show()
        plt.close(fig)
        return True

    def file_stats_chart(self, text, save_path=None, show=True):
        words = len(text.split())
        chars = len(text)
        lines = len(text.splitlines())

        fig, ax = plt.subplots()
        ax.bar(["Words", "Characters", "Lines"], [words, chars, lines])
        ax.set_title("File Statistics")

        if save_path:
            fig.savefig(save_path, bbox_inches='tight')
        if show:
            plt.show()
        plt.close(fig)
        return True

    def pie_chart(self, text, save_path=None, show=True):
        words = len(text.split())
        chars = len(text)
        lines = len(text.splitlines())

        fig, ax = plt.subplots()
        ax.pie(
            [words, chars, lines],
            labels=["Words", "Chars", "Lines"],
            autopct='%1.1f%%'
        )
        ax.set_title("Data Distribution")

        if save_path:
            fig.savefig(save_path, bbox_inches='tight')
        if show:
            plt.show()
        plt.close(fig)
        return True