from tkinter import *
from tkinter import messagebox, font
from PIL import Image, ImageTk
import random
import os

"""
Exercise 01: Math Quiz Application
An object-oriented Tkinter quiz that generates 10 random arithmetic questions
across three difficulty levels and tracks the user's score.
Techniques: Classes, dynamic frame clearing, random.randint(),
input validation via try-except, event-driven button commands.
"""

# Blackboard background, Difficulty backgrounds, and Small Icon filenames
blackboard_image = "mathquizbg.jpg"
small_icon_file = "iconmathquiz.png"

difficulty_images = {
    "Easy": "easymathbg.jpg",
    "Moderate": "moderatemathbg.jpg",
    "Advance": "advancemathbg.jpg",
}

class mathquizs:
    # Initialize the main application window and variables
    def __init__(self, root):
        self.root = root
        self.root.title("Math Quizs")
        self.root.geometry("1200x800")
        self.root.configure(bg='gray')

        # Window icon reference 
        self.icon_photo_image = None
        if os.path.exists(small_icon_file):
            self.set_window_icon(small_icon_file)

        # Quiz Tally Variables
        self.difficulty = None
        self.question = 0
        self.score = 0
        self.total_question = 10

        # Background image and canvas item tracking
        self.bg_original_image = None
        self.bg_photo_image = None
        self.quiz_items = []
        self.answer_input = None

        # Main container canvas for switching pages over the background image
        self.canvas = Canvas(self.root, highlightthickness=0, bd=0, bg='gray')
        self.canvas.pack(expand=True, fill=BOTH)
        self.canvas.bind("<Configure>", self._resize_bg)

        self.title_font = font.Font(family="Arial", size=24, weight="bold")

        if os.path.exists(blackboard_image):
            self.set_background_image(blackboard_image)

        # Load the initial welcome screen
        self.start_page()

    # Sets the small icon file on the window
    def set_window_icon(self, file_path):
        try:
            if os.path.splitext(file_path)[1].lower() == ".ico":
                self.root.iconbitmap(file_path)
            else:
                img = Image.open(file_path).resize((32, 32), Image.Resampling.LANCZOS)
                self.icon_photo_image = ImageTk.PhotoImage(img)
                self.root.iconphoto(True, self.icon_photo_image)
        except Exception as e:
            messagebox.showerror("Icon Error", f"Could not load icon:\n{e}")

    # Loads the background image
    def set_background_image(self, file_path):
        try:
            self.bg_original_image = Image.open(file_path)
            self._render_bg(
                max(self.canvas.winfo_width(), 1200),
                max(self.canvas.winfo_height(), 800),
            )
        except Exception as e:
            messagebox.showerror("Image Error", f"Could not load image:\n{e}")

    # Resizes the background image when the window changes size
    def _resize_bg(self, event):
        if self.bg_original_image and event.width > 1 and event.height > 1:
            self._render_bg(event.width, event.height)

    # Draws and keeps the background image behind quiz items
    def _render_bg(self, width, height):
        resized = self.bg_original_image.resize((width, height), Image.Resampling.LANCZOS)
        self.bg_photo_image = ImageTk.PhotoImage(resized)
        self.canvas.delete("bg_img")
        self.canvas.create_image(0, 0, image=self.bg_photo_image, anchor=NW, tags="bg_img")
        self.canvas.lower("bg_img")

    # Reusable helper to create custom styled labels
    def create_label(self, text, y_pos, font_size=15, fg_color='black', font_family='Arial'):
        cx = max(self.canvas.winfo_width(), 1200) // 2
        style_label = self.canvas.create_text(
            cx,
            y_pos,
            text=text,
            font=(font_family, font_size, "bold"),
            fill=fg_color,
            justify="center",
        )
        self.quiz_items.append(style_label)
        return style_label

    # Reusable helper to create custom styled buttons
    def create_button(self, text, command, y_pos, bg_color='white', fg_color='black', font_family='Roboto', font_size=14):
        cx = max(self.canvas.winfo_width(), 1200) // 2
        btn = Button(
            self.canvas,
            text=text,
            command=command,
            font=(font_family, font_size, "bold"),
            bg=bg_color,
            fg=fg_color,
            activebackground='#38BDF8',
            activeforeground='#0F172A',
            padx=18,
            pady=6,
        )
        btn_item = self.canvas.create_window(cx, y_pos, window=btn)
        self.quiz_items.append(btn_item)
        return btn

    # Displays the welcome page
    def start_page(self):
        if os.path.exists(blackboard_image):
            self.set_background_image(blackboard_image)
        self.clear_frame()
        self.create_label("Math Quiz", 220, 30, fg_color='#38BDF8', font_family='Impact')
        self.create_label("Try and know your arithemtic skills", 290, 18, fg_color='#A5F3FC', font_family='Trebuchet MS')
        self.create_button("Start", self.difficulty_select, 370, bg_color='#0F172A', fg_color='#4ADE80')

    # Displays the difficulty selection menu
    def difficulty_select(self):
        self.clear_frame()
        self.create_label("Select Quiz Difficulty", 180, 24, fg_color='#F472B6', font_family='Impact')
        difficulties = [
            ("Easy (0-10)", "Easy"),
            ("Moderate (11-100)", "Moderate"),
            ("Advance (101-999)", "Advance")
        ]

        y = 260
        for label, diff in difficulties:
            self.create_button(label, lambda d=diff: self.start_quiz(d), y, bg_color='#1E293B', fg_color='#38BDF8', font_family='Consolas')
            y += 85

    # Randomly generates math problems based on the selected difficulty
    def generate_problems(self):
        difficulty_range = {
            "Easy": (0, 10),
            "Moderate": (11, 100),
            "Advance": (101, 999)
        }

        num_range = difficulty_range[self.difficulty]
        num1 = random.randint(*num_range)
        num2 = random.randint(*num_range)
        operator = random.choice(['+', '-'])
        answer = num1 + num2 if operator == '+' else num1 - num2
        return f'{num1} {operator} {num2}', answer

    # Resets variables, switches background for the chosen difficulty, and starts the quiz
    def start_quiz(self, difficulty):
        self.difficulty = difficulty
        self.question = 0
        self.score = 0

        chosen_bg = difficulty_images.get(difficulty)
        if chosen_bg and os.path.exists(chosen_bg):
            self.set_background_image(chosen_bg)
        elif os.path.exists(blackboard_image):
            self.set_background_image(blackboard_image)

        self.next_question()

    # Loads the next question or finishes the quiz if the limit is reached
    def next_question(self):
        if self.question >= self.total_question:
            self.quiz_complete()
            return

        self.clear_frame()
        self.question += 1
        self.current_problem, self.correct_answer = self.generate_problems()
        self.create_label(f"Question {self.question}/{self.total_question}", 190, 22, fg_color='black', font_family='Consolas')
        self.create_label(f"{self.current_problem} = ?", 250, 22, fg_color='black', font_family='Courier New')

        # Input box for the user's answer
        cx = max(self.canvas.winfo_width(), 1200) // 2
        self.answer_input = Entry(
            self.canvas,
            font=('Courier New', 16, 'bold'),
            bg='white',
            fg='black',
            insertbackground='black',
            bd=2,
            relief='groove',
            justify='center'
        )
        entry_item = self.canvas.create_window(cx, 325, window=self.answer_input)
        self.quiz_items.append(entry_item)
        self.answer_input.focus()
        self.answer_input.bind("<Return>", lambda e: self.check_answer())

        self.create_button("Enter", self.check_answer, 405, bg_color='#0F172A', fg_color='#38BDF8', font_family='Consolas')

    # Validates the user's input against the correct answer
    def check_answer(self):
        try:
            user_answer = int(self.answer_input.get())
            if user_answer == self.correct_answer:
                self.score += 1
            self.next_question()
        except ValueError:
            messagebox.showerror("Invalid Input", "Please enter a valid number.")

    # Displays final score and feedback when the quiz ends
    def quiz_complete(self):
        self.clear_frame()
        self.create_label("Quiz Complete", 190, 28, fg_color='#4ADE80', font_family='Impact')
        percentage = (self.score / self.total_question) * 100
        self.create_label(f"Your Score: {self.score}/{self.total_question}\n{percentage:.1f}%", 270, 22, fg_color='black', font_family='Consolas')

        if percentage == 100:
            total_output = "Perfect!, Unbelievable!"
        elif percentage >= 80:
            total_output = "Good Job!"
        elif percentage >= 60:
            total_output = "Nice"
        else:
            total_output = "You can do Better! I know it!\nJust need to study more."

        self.create_label(total_output, 355, 18, fg_color='black', font_family='Trebuchet MS')
        self.create_button("Try Again?", self.start_page, 440, bg_color='#0F172A', fg_color='#F472B6', font_family='Consolas')

    # Clears all widgets/items from the canvas for page switching
    def clear_frame(self):
        for item in self.quiz_items:
            self.canvas.delete(item)
        self.quiz_items.clear()
        self.answer_input = None

# Main entry point to run the application
def main():
    root = Tk()
    app = mathquizs(root)
    root.mainloop()

if __name__ == "__main__":
    main()