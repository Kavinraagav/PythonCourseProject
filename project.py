import tkinter as tk
from tkinter import messagebox, ttk
import json
import random
import os

PRIMARY_COLOR = "#22223b"
ACCENT_COLOR = "#f2e9e4"
RIGHT_ANS_COLOR = "#52b788"
WRONG_ANS_COLOR = "#d90429"
QUESTION_FONT = ("Comic Sans MS", 14, "bold")
OPTION_FONT = ("Arial", 13)
BUTTON_FONT = ("Verdana", 11, "bold")

def load_questions(filename):
    with open(filename, 'r') as f:
        return json.load(f)

class QuizApp:
    def __init__(self, root, questions):
        self.root = root
        self.root.title("🌟 Text-Based Quiz Adventure! 🌟")
        self.root.geometry('570x400')
        self.root.resizable(False, False)
        self.questions = questions
        random.shuffle(self.questions)
        self.score = 0
        self.question_index = 0
        self.selected = None
        self.main_bg(PRIMARY_COLOR)

        self.build_start_screen()

    def build_start_screen(self):
        for widget in self.root.winfo_children():
            widget.destroy()
        tk.Label(self.root, text="Welcome to the Quiz Adventure!",
                 bg=PRIMARY_COLOR, fg=ACCENT_COLOR, font=("Comic Sans MS", 22, "bold")
        ).pack(pady=30)
        tk.Label(self.root, text="Test your knowledge and have fun!",
                 bg=PRIMARY_COLOR, fg="#a3c4bc", font=("Verdana", 13, "italic")
        ).pack(pady=5)
        tk.Button(self.root, text="Start Quiz", font=BUTTON_FONT,
                  bg="#9d4edd", fg="white", activebackground="#a3c4bc",
                  relief=tk.RAISED, command=self.start_quiz).pack(pady=30)

    def start_quiz(self):
        self.score = 0
        self.question_index = 0
        random.shuffle(self.questions)
        self.show_question()

    def main_bg(self, color):
        self.root['bg'] = color

    def show_question(self):
        for widget in self.root.winfo_children():
            widget.destroy()
        q = self.questions[self.question_index]
        tk.Label(self.root, text=f"Question {self.question_index + 1} of {len(self.questions)}",
                 bg=PRIMARY_COLOR, fg="#fff", font=("Verdana", 11)).pack(anchor="nw", padx=15, pady=10)

        self.progress = ttk.Progressbar(self.root, orient="horizontal", length=520,
                                        mode="determinate", maximum=len(self.questions))
        self.progress['value'] = self.question_index
        self.progress.pack(pady=(0, 10))
        ttk.Style().theme_use('clam')
        ttk.Style().configure("TProgressbar", troughcolor=PRIMARY_COLOR, background="#f9c74f")

        self.question_label = tk.Label(self.root, text=q['question'],
                                       bg=PRIMARY_COLOR, fg=ACCENT_COLOR, wraplength=530, font=QUESTION_FONT)
        self.question_label.pack(pady=20)

        self.var = tk.StringVar()
        self.options = []
        for idx, opt in enumerate(q['options']):
            rb = tk.Radiobutton(self.root, text=opt, variable=self.var, value=opt[0],
                                bg=PRIMARY_COLOR, fg="#e36414", selectcolor=ACCENT_COLOR, font=OPTION_FONT,
                                activebackground=PRIMARY_COLOR, anchor="w")
            rb.pack(fill='x', padx=45, pady=2)
            self.options.append(rb)

        self.next_btn = tk.Button(self.root, text="Submit", font=BUTTON_FONT, bg="#4ea8de",
                                  fg="white", command=self.submit_answer)
        self.next_btn.pack(pady=25)

        self.score_label = tk.Label(self.root, text=f"Score: {self.score} / {len(self.questions)}",
                                    bg=PRIMARY_COLOR, fg="#b5ead7", font=("Verdana", 11, "bold"))
        self.score_label.pack(anchor='se', padx=20)

    def submit_answer(self):
        answer = self.var.get()
        if not answer:
            messagebox.showinfo("Pick one!", "Please select an answer to continue.")
            return
        q = self.questions[self.question_index]
        for rb in self.options:
            rb.config(state='disabled')
        # Show feedback
        if answer == q['answer']:
            self.score += 1
            self.highlight_option(q['answer'], RIGHT_ANS_COLOR)
        else:
            self.highlight_option(answer, WRONG_ANS_COLOR)
            self.highlight_option(q['answer'], RIGHT_ANS_COLOR)
        self.score_label.config(text=f"Score: {self.score} / {len(self.questions)}")
        self.next_btn.config(text="Next", command=self.next_question)

    def highlight_option(self, letter, color):
        for rb in self.options:
            if rb['value'] == letter:
                rb.config(bg=color, fg='white')

    def next_question(self):
        self.question_index += 1
        if self.question_index < len(self.questions):
            self.show_question()
        else:
            self.show_result()

    def show_result(self):
        for widget in self.root.winfo_children():
            widget.destroy()
        percent = int((self.score / len(self.questions)) * 100)
        emoji = "👏" if percent >= 80 else "🙂"
        tk.Label(self.root, text="Quiz Finished!", bg=PRIMARY_COLOR, fg="#ffd700",
                 font=("Comic Sans MS", 24, "bold")).pack(pady=35)
        tk.Label(self.root, text=f"Your Score: {self.score} / {len(self.questions)}",
                 bg=PRIMARY_COLOR, fg=ACCENT_COLOR, font=("Arial", 18, "bold")).pack(pady=10)
        tk.Label(self.root, text=f"{emoji}  You got {percent}% correct!  {emoji}",
                 bg=PRIMARY_COLOR, fg="#e07a5f", font=("Verdana", 15)).pack(pady=8)
        tk.Button(self.root, text="Play Again", font=BUTTON_FONT,
                  bg="#52b788", fg="white", command=self.build_start_screen).pack(pady=22)
        tk.Button(self.root, text="Exit", font=BUTTON_FONT,
                  bg="#d90429", fg="white", command=self.root.destroy).pack(pady=5)

def main():
    filename = 'questions.json.txt'  # <--- Changed for your file
    if not os.path.exists(filename):
        messagebox.showerror("File Not Found", f"Could not find questions file: {filename}")
        return
    questions = load_questions(filename)
    root = tk.Tk()
    app = QuizApp(root, questions)
    root.mainloop()

if __name__ == "__main__":
    main()
