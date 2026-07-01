import os
import tkinter as tk
from tkinter import filedialog, messagebox
from file_manager import FileManager
from processor import Processor
from classifier import Classifier
from analytics import Analytics

fm = FileManager()
pr = Processor()
cl = Classifier()
an = Analytics()

class App:

    def __init__(self, root):
        self.root = root
        self.root.title("Intelligent File Management System")
        self.root.geometry("1000x650")

        self.create_buttons()

        self.status_label = tk.Label(self.root, text="No file loaded", anchor='w')
        self.status_label.pack(fill='x', padx=5, pady=(0, 5))

        self.text = tk.Text(
            root,
            bg="#1e1e1e",
            fg="white",
            insertbackground="white"
        )
        self.text.pack(fill='both', expand=True, padx=5, pady=(0, 5))

    def create_buttons(self):
        frame = tk.Frame(self.root)
        frame.pack(side='top', fill='x', anchor='nw', padx=5, pady=5)

        tk.Button(frame, text="Open", command=self.open_file).grid(row=0, column=0, padx=2)
        tk.Button(frame, text="Save", command=self.save_file).grid(row=0, column=1, padx=2)
        tk.Button(frame, text="Find", command=self.find).grid(row=0, column=2, padx=2)
        tk.Button(frame, text="Replace", command=self.replace).grid(row=0, column=3, padx=2)
        tk.Button(frame, text="Stats", command=self.stats).grid(row=0, column=4, padx=2)
        tk.Button(frame, text="Classify", command=self.classify).grid(row=0, column=5, padx=2)

        tk.Button(frame, text="Word Chart", command=self.word_chart).grid(row=1, column=0, padx=2, pady=2)
        tk.Button(frame, text="Stats Chart", command=self.stats_chart).grid(row=1, column=1, padx=2, pady=2)
        tk.Button(frame, text="Pie Chart", command=self.pie_chart).grid(row=1, column=2, padx=2, pady=2)

    # ---------- FILE ----------
    def open_file(self):
        path = filedialog.askopenfilename()
        if not path:
            return

        content = fm.read_file(path)
        self.text.delete("1.0", tk.END)
        self.text.insert("1.0", content)

        lower_path = path.lower()
        self.loaded_path = path
        self.is_preview = lower_path.endswith(('.pdf', '.docx', '.xlsx'))
        self.can_overwrite = self.is_text_file_extension(path) and not self.is_preview

        if self.can_overwrite:
            self.path = path
            self.status_label.config(text=f"Loaded file: {os.path.basename(path)}")
        else:
            self.path = None
            self.status_label.config(text=f"Loaded preview: {os.path.basename(path)}")

    def save_file(self):
        if not hasattr(self, "loaded_path"):
            messagebox.showerror("Error", "Open a file first!")
            return

        content = self.text.get("1.0", tk.END)

        if self.path:
            result = fm.write_file(self.path, content)
            messagebox.showinfo("Status", result)
            return

        result = fm.write_file(self.get_download_path('edited', '.txt'), content)
        messagebox.showinfo("Status", f"File saved to {self.get_download_path('edited', '.txt')}")

    def download_file(self):
        if not hasattr(self, "loaded_path"):
            messagebox.showerror("Error", "Open a file first!")
            return

        content = self.text.get("1.0", tk.END)
        download_path = self.get_download_path('download', '.txt')
        result = fm.write_file(download_path, content)
        messagebox.showinfo("Status", f"Downloaded to {download_path}" if result == 'File Saved Successfully' else result)

    def get_download_folder(self):
        downloads = os.path.join(os.path.expanduser('~'), 'Downloads')
        return downloads if os.path.isdir(downloads) else os.getcwd()

    def get_download_path(self, suffix, extension):
        base_name = os.path.splitext(os.path.basename(self.loaded_path))[0] if hasattr(self, 'loaded_path') else 'file'
        return os.path.join(self.get_download_folder(), f"{base_name}_{suffix}{extension}")

    def is_text_file_extension(self, path):
        return os.path.splitext(path.lower())[1] in {
            '.txt', '.md', '.csv', '.py', '.json', '.xml', '.html', '.htm',
            '.log', '.ini', '.cfg', '.yaml', '.yml', '.js', '.css', '.ts',
            '.java', '.c', '.cpp', '.h', '.cs'
        }

    # ---------- PROCESS ----------
    def find(self):
        word = self.simple_input("Enter word")
        content = self.text.get("1.0", tk.END)

        count = pr.find_word(content, word)
        messagebox.showinfo("Result", f"{word} found {count} times")

    def replace(self):
        old = self.simple_input("Old word")
        new = self.simple_input("New word")

        content = self.text.get("1.0", tk.END)
        updated = pr.replace_word(content, old, new)

        self.text.delete("1.0", tk.END)
        self.text.insert("1.0", updated)

    def stats(self):
        content = self.text.get("1.0", tk.END)
        w, c, l = pr.stats(content)

        messagebox.showinfo("Stats", f"Words: {w}\nChars: {c}\nLines: {l}")

    # ---------- AI ----------
    def classify(self):
        content = self.text.get("1.0", tk.END)
        result = cl.classify(content)

        messagebox.showinfo("File Type", result)

    # ---------- DASHBOARD ----------
    def word_chart(self):
        an.word_frequency(self.text.get("1.0", tk.END), show=True)

    def stats_chart(self):
        an.file_stats_chart(self.text.get("1.0", tk.END), show=True)

    def pie_chart(self):
        an.pie_chart(self.text.get("1.0", tk.END), show=True)

    def download_word_chart(self):
        self.download_chart(an.word_frequency, "word-frequency.png")

    def download_stats_chart(self):
        self.download_chart(an.file_stats_chart, "file-statistics.png")

    def download_pie_chart(self):
        self.download_chart(an.pie_chart, "data-distribution.png")

    def download_chart(self, chart_func, default_name):
        download_path = os.path.join(self.get_download_folder(), default_name)
        content = self.text.get("1.0", tk.END)
        result = chart_func(content, save_path=download_path, show=False)

        if result is True:
            messagebox.showinfo("Saved", f"Chart downloaded to {download_path}")
        else:
            messagebox.showerror("Error", result)

    # ---------- INPUT ----------
    def simple_input(self, prompt):
        win = tk.Toplevel()
        tk.Label(win, text=prompt).pack()

        entry = tk.Entry(win)
        entry.pack()

        value = []

        def submit():
            value.append(entry.get())
            win.destroy()

        tk.Button(win, text="OK", command=submit).pack()
        win.wait_window()

        return value[0] if value else ""


# RUN
root = tk.Tk()
app = App(root)
root.mainloop()