"""Traffic Sign Silhouette Quiz

Identify the category of a road sign from its shape and colours.
Each round shows a sign (optionally as a bare silhouette), you pick one of
six categories, and the app explains the shape/colour rule behind the answer.
"""

import math
import random
import tkinter as tk
from tkinter import ttk

CANVAS = 300
CX = CY = CANVAS / 2

RED = "#d62828"
BLUE = "#1d4ed8"
WHITE = "#ffffff"
BLACK = "#1b1b1b"

CATEGORIES = ["Stop", "Give Way", "Prohibition", "Warning", "Mandatory", "Information"]

RULES = {
    "Stop": "Stop signs are red octagons, the only eight-sided road sign.",
    "Give Way": "Give Way signs are downward-pointing triangles with a red border.",
    "Prohibition": "Prohibition signs are circles with a red border or red fill. They say what you must not do.",
    "Warning": "Warning signs are upward-pointing triangles with a red border. They flag hazards ahead.",
    "Mandatory": "Mandatory signs are solid blue circles with white symbols. They say what you must do.",
    "Information": "Information signs are blue squares or rectangles. They give helpful facts, not orders.",
}

# (category, symbol id, display name)
SIGNS = [
    ("Stop", "stop", "Stop"),
    ("Give Way", "giveway", "Give way"),
    ("Prohibition", "speed", "Speed limit 50"),
    ("Prohibition", "noentry", "No entry"),
    ("Prohibition", "noleft", "No left turn"),
    ("Warning", "exclaim", "Other danger"),
    ("Warning", "pedestrian", "Pedestrian crossing"),
    ("Warning", "curve", "Bend ahead"),
    ("Mandatory", "ahead", "Ahead only"),
    ("Mandatory", "turnright", "Turn right"),
    ("Mandatory", "turnleft", "Turn left"),
    ("Information", "parking", "Parking"),
    ("Information", "hospital", "Hospital"),
    ("Information", "info", "Information point"),
]

QUESTIONS_PER_ROUND = 10


# ---------------- geometry helpers ----------------
def flat(points):
    return [c for p in points for c in p]


def rotate(points, deg, cx=CX, cy=CY):
    a = math.radians(deg)
    ca, sa = math.cos(a), math.sin(a)
    out = []
    for x, y in points:
        dx, dy = x - cx, y - cy
        out.append((cx + dx * ca - dy * sa, cy + dx * sa + dy * ca))
    return out


def scale(points, k, cx, cy):
    return [(cx + (x - cx) * k, cy + (y - cy) * k) for x, y in points]


def octagon(r=112):
    return [(CX + r * math.cos(math.radians(22.5 + 45 * i)),
             CY + r * math.sin(math.radians(22.5 + 45 * i))) for i in range(8)]


def triangle_up():
    return [(CX, 38), (CX + 120, 246), (CX - 120, 246)]


def triangle_down():
    return [(CX - 120, 54), (CX + 120, 54), (CX, 262)]


def centroid(points):
    return (sum(p[0] for p in points) / len(points), sum(p[1] for p in points) / len(points))


ARROW = [(138, 205), (138, 148), (112, 148), (150, 96), (188, 148), (162, 148), (162, 205)]


# ---------------- drawing ----------------
def draw_base(c, symbol):
    """Draw only the shape and colours (the silhouette)."""
    if symbol == "stop":
        c.create_polygon(flat(octagon(112)), fill=RED, outline=WHITE, width=0)
        c.create_polygon(flat(octagon(98)), fill=RED, outline=WHITE, width=4)
    elif symbol == "giveway":
        outer = triangle_down()
        c.create_polygon(flat(outer), fill=RED, outline=RED, width=6, joinstyle="round")
        cx, cy = centroid(outer)
        c.create_polygon(flat(scale(outer, 0.62, cx, cy)), fill=WHITE, outline=WHITE)
    elif symbol in ("exclaim", "pedestrian", "curve"):
        outer = triangle_up()
        c.create_polygon(flat(outer), fill=RED, outline=RED, width=6, joinstyle="round")
        cx, cy = centroid(outer)
        c.create_polygon(flat(scale(outer, 0.72, cx, cy + 6)), fill=WHITE, outline=WHITE)
    elif symbol in ("speed", "noleft"):
        c.create_oval(CX - 112, CY - 112, CX + 112, CY + 112, fill=RED, outline=RED)
        c.create_oval(CX - 84, CY - 84, CX + 84, CY + 84, fill=WHITE, outline=WHITE)
    elif symbol == "noentry":
        c.create_oval(CX - 112, CY - 112, CX + 112, CY + 112, fill=RED, outline=RED)
    elif symbol in ("ahead", "turnright", "turnleft"):
        c.create_oval(CX - 112, CY - 112, CX + 112, CY + 112, fill=BLUE, outline=WHITE, width=4)
    elif symbol in ("parking", "hospital", "info"):
        c.create_rectangle(CX - 105, CY - 105, CX + 105, CY + 105, fill=BLUE, outline=WHITE, width=0)
        c.create_rectangle(CX - 96, CY - 96, CX + 96, CY + 96, fill=BLUE, outline=WHITE, width=3)


def draw_symbol(c, symbol):
    """Draw the pictogram or lettering on top of the base shape."""
    if symbol == "stop":
        c.create_text(CX, CY, text="STOP", fill=WHITE, font=("Arial", 44, "bold"))
    elif symbol == "speed":
        c.create_text(CX, CY, text="50", fill=BLACK, font=("Arial", 68, "bold"))
    elif symbol == "noentry":
        c.create_rectangle(CX - 80, CY - 16, CX + 80, CY + 16, fill=WHITE, outline=WHITE)
    elif symbol == "noleft":
        pts = rotate(ARROW, -90)
        c.create_polygon(flat(scale(pts, 0.75, CX, CY)), fill=BLACK, outline=BLACK)
        c.create_line(CX - 60, CY - 60, CX + 60, CY + 60, fill=RED, width=14)
    elif symbol == "exclaim":
        c.create_rectangle(CX - 9, 110, CX + 9, 185, fill=BLACK, outline=BLACK)
        c.create_oval(CX - 11, 198, CX + 11, 220, fill=BLACK, outline=BLACK)
    elif symbol == "pedestrian":
        c.create_oval(CX - 12, 108, CX + 12, 132, fill=BLACK, outline=BLACK)
        c.create_line(CX, 134, CX, 188, fill=BLACK, width=10, capstyle="round")
        c.create_line(CX, 188, CX - 20, 228, fill=BLACK, width=9, capstyle="round")
        c.create_line(CX, 188, CX + 20, 228, fill=BLACK, width=9, capstyle="round")
        c.create_line(CX, 150, CX - 24, 176, fill=BLACK, width=8, capstyle="round")
        c.create_line(CX, 150, CX + 24, 176, fill=BLACK, width=8, capstyle="round")
    elif symbol == "curve":
        c.create_line(CX - 20, 232, CX - 20, 180, CX + 6, 150, fill=BLACK, width=14,
                      joinstyle="round", capstyle="butt")
        head = [(CX + 26, 126), (CX + 19, 160), (CX - 8, 136)]
        c.create_polygon(flat(head), fill=BLACK, outline=BLACK)
    elif symbol == "ahead":
        c.create_polygon(flat(ARROW), fill=WHITE, outline=WHITE)
    elif symbol == "turnright":
        c.create_polygon(flat(rotate(ARROW, 90)), fill=WHITE, outline=WHITE)
    elif symbol == "turnleft":
        c.create_polygon(flat(rotate(ARROW, -90)), fill=WHITE, outline=WHITE)
    elif symbol == "parking":
        c.create_text(CX, CY, text="P", fill=WHITE, font=("Arial", 110, "bold"))
    elif symbol == "hospital":
        c.create_text(CX, CY, text="H", fill=WHITE, font=("Arial", 110, "bold"))
    elif symbol == "info":
        c.create_text(CX, CY, text="i", fill=WHITE, font=("Times New Roman", 120, "bold italic"))


def draw_sign(c, symbol, reveal):
    c.delete("all")
    c.create_rectangle(0, 0, CANVAS, CANVAS, fill="#e9eef2", outline="")
    draw_base(c, symbol)
    if reveal:
        draw_symbol(c, symbol)


# ---------------- app ----------------
class QuizApp:
    def __init__(self, root):
        self.root = root
        root.title("Traffic Sign Silhouette Quiz")
        root.resizable(False, False)

        self.silhouette_var = tk.BooleanVar(value=True)
        self.questions = []
        self.index = 0
        self.score = 0
        self.streak = 0
        self.best_streak = 0
        self.answered = False
        self.missed = []

        self._build_ui()
        self.root.bind("<Return>", lambda e: self.next_question() if self.answered else None)
        self.root.bind("<space>", lambda e: self.next_question() if self.answered else None)
        for i in range(len(CATEGORIES)):
            self.root.bind(str(i + 1), lambda e, i=i: self.answer(CATEGORIES[i]))
        self.start_round()

    def _build_ui(self):
        main = ttk.Frame(self.root, padding=14)
        main.pack()

        top = ttk.Frame(main)
        top.pack(fill="x")
        self.progress_var = tk.StringVar()
        self.score_var = tk.StringVar()
        ttk.Label(top, textvariable=self.progress_var, font=("Segoe UI", 11, "bold")).pack(side="left")
        ttk.Label(top, textvariable=self.score_var, font=("Segoe UI", 11)).pack(side="right")

        self.canvas = tk.Canvas(main, width=CANVAS, height=CANVAS, highlightthickness=1,
                                highlightbackground="#b8c2cc")
        self.canvas.pack(pady=10)

        ttk.Label(main, text="Which category does this sign belong to?",
                  font=("Segoe UI", 11)).pack()

        grid = ttk.Frame(main)
        grid.pack(pady=8)
        self.choice_buttons = {}
        for i, cat in enumerate(CATEGORIES):
            b = tk.Button(grid, text=f"{i + 1}. {cat}", width=16, pady=8,
                          font=("Segoe UI", 10, "bold"), bg="#f1f5f9", relief="groove",
                          command=lambda c=cat: self.answer(c))
            b.grid(row=i // 3, column=i % 3, padx=4, pady=4)
            self.choice_buttons[cat] = b

        self.feedback_var = tk.StringVar()
        self.feedback = tk.Label(main, textvariable=self.feedback_var, wraplength=430,
                                 justify="center", font=("Segoe UI", 10), height=4)
        self.feedback.pack(pady=(4, 6))

        bottom = ttk.Frame(main)
        bottom.pack(fill="x")
        ttk.Checkbutton(bottom, text="Shape and colour only (hide symbols)",
                        variable=self.silhouette_var, command=self.redraw).pack(side="left")
        self.next_btn = ttk.Button(bottom, text="Next (Enter)", command=self.next_question)
        self.next_btn.pack(side="right")

    # ----- flow -----
    def start_round(self):
        self.questions = random.sample(SIGNS, QUESTIONS_PER_ROUND)
        self.index = 0
        self.score = 0
        self.streak = 0
        self.best_streak = 0
        self.missed = []
        self.show_question()

    def show_question(self):
        self.answered = False
        cat, symbol, name = self.questions[self.index]
        self.progress_var.set(f"Question {self.index + 1} of {len(self.questions)}")
        self.update_score()
        self.feedback_var.set("Pick a category.")
        self.feedback.config(fg="#444")
        for b in self.choice_buttons.values():
            b.config(state="normal", bg="#f1f5f9")
        self.next_btn.config(state="disabled", text="Next (Enter)")
        self.redraw()

    def redraw(self):
        _, symbol, _ = self.questions[self.index]
        reveal = self.answered or not self.silhouette_var.get()
        draw_sign(self.canvas, symbol, reveal)

    def update_score(self):
        self.score_var.set(f"Score: {self.score}   Streak: {self.streak}")

    def answer(self, choice):
        if self.answered or not self.questions or self.index >= len(self.questions):
            return
        self.answered = True
        correct, _, name = self.questions[self.index]
        for b in self.choice_buttons.values():
            b.config(state="disabled")
        if choice == correct:
            self.score += 1
            self.streak += 1
            self.best_streak = max(self.best_streak, self.streak)
            self.choice_buttons[choice].config(bg="#b7e4c7")
            self.feedback_var.set(f"Correct! This is the \"{name}\" sign.\n{RULES[correct]}")
            self.feedback.config(fg="#1b7a3a")
        else:
            self.streak = 0
            self.missed.append(correct)
            self.choice_buttons[choice].config(bg="#f5b5b5")
            self.choice_buttons[correct].config(bg="#b7e4c7")
            self.feedback_var.set(f"Not quite. This is the \"{name}\" sign, a {correct} sign.\n{RULES[correct]}")
            self.feedback.config(fg="#b42323")
        self.update_score()
        last = self.index == len(self.questions) - 1
        self.next_btn.config(state="normal", text="See results" if last else "Next (Enter)")
        self.redraw()

    def next_question(self):
        if not self.answered:
            return
        if self.index == len(self.questions) - 1:
            self.show_results()
            return
        self.index += 1
        self.show_question()

    def show_results(self):
        total = len(self.questions)
        pct = round(self.score / total * 100)
        if pct == 100:
            verdict = "Perfect round!"
        elif pct >= 70:
            verdict = "Well done."
        elif pct >= 40:
            verdict = "Getting there. Review the shape rules below."
        else:
            verdict = "Keep practising. Shapes and colours are the key."

        win = tk.Toplevel(self.root)
        win.title("Results")
        win.resizable(False, False)
        win.transient(self.root)
        win.grab_set()
        f = ttk.Frame(win, padding=18)
        f.pack()
        ttk.Label(f, text=f"{self.score} / {total}  ({pct}%)", font=("Segoe UI", 20, "bold")).pack()
        ttk.Label(f, text=verdict, font=("Segoe UI", 11)).pack(pady=(2, 6))
        ttk.Label(f, text=f"Best streak: {self.best_streak}").pack()
        if self.missed:
            ttk.Label(f, text="Categories to review:", font=("Segoe UI", 10, "bold")).pack(pady=(10, 2))
            for cat in sorted(set(self.missed)):
                ttk.Label(f, text=f"{cat}: {RULES[cat]}", wraplength=380, justify="left").pack(anchor="w", pady=1)
        row = ttk.Frame(f)
        row.pack(pady=(14, 0))
        ttk.Button(row, text="Play again", command=lambda: (win.destroy(), self.start_round())).pack(side="left", padx=4)
        ttk.Button(row, text="Quit", command=self.root.destroy).pack(side="left", padx=4)


def main():
    root = tk.Tk()
    QuizApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
