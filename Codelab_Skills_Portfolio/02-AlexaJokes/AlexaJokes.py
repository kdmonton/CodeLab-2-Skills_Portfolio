from tkinter import *
from tkinter import messagebox
from PIL import Image, ImageTk
import random
import os

"""
Exercise 02: Alexa Joke Generator
A procedural Tkinter app that loads jokes from an external text file and
displays the setup and punchline on user interaction.
Techniques: File read, string parsing (.split, .strip),
global variables for shared state, dynamic widget state (normal/disabled).
"""

# Icon and background image filenames 
small_icon_file = "alexaicon1.png"
main_bg_image = "punchalexabg.png"
setup_bg_images = ["setupalexabg.jpg"]
punchline_bg_image = "mainalexabg.jpg"

# Warm sunset & slate palette
bg_dark = "#1E1B18"
header_bg = "#D97706"
header_fg = "#FFFBEB"
btn_setup_bg = "#EA580C"
btn_setup_fg = "#FFFFFF"
btn_answer_bg = "#0284C7"
btn_answer_fg = "#FFFFFF"
btn_quit_bg = "#334155"
btn_quit_fg = "#F8FAFC"
txt_bg = "#FFFBEB"
txt_fg = "#1C1917"

root = Tk()
root.title("Alexa, tell me a Joke")
root.geometry("500x500")
root.resizable(False, False)
root.configure(bg=bg_dark)

# Image references
icon_photo_image = None
bg_photo_image = None
current_joke = None
setup_bg_index = 0


def set_window_icon(file_path):
    global icon_photo_image
    if not file_path or not os.path.exists(file_path):
        return
    try:
        if os.path.splitext(file_path)[1].lower() == ".ico":
            root.iconbitmap(file_path)
        else:
            img = Image.open(file_path).resize((32, 32), Image.Resampling.LANCZOS)
            icon_photo_image = ImageTk.PhotoImage(img)
            root.iconphoto(True, icon_photo_image)
    except Exception as e:
        messagebox.showerror("Icon Error", f"Could not load icon:\n{e}")


def set_background_image(file_path):
    global bg_photo_image
    if not file_path or not os.path.exists(file_path):
        bg_canvas.delete("bg_img")
        bg_canvas.configure(bg=bg_dark)
        return
    try:
        img = Image.open(file_path).resize((500, 500), Image.Resampling.LANCZOS)
        bg_photo_image = ImageTk.PhotoImage(img)
        bg_canvas.delete("bg_img")
        bg_canvas.create_image(0, 0, image=bg_photo_image, anchor=NW, tags="bg_img")
        bg_canvas.lower("bg_img")
    except Exception as e:
        messagebox.showerror("Background Error", f"Could not load background:\n{e}")


def get_next_setup_bg():
    global setup_bg_index
    valid_bgs = [img for img in setup_bg_images if os.path.exists(img)]
    if not valid_bgs:
        return main_bg_image
    chosen = valid_bgs[setup_bg_index % len(valid_bgs)]
    setup_bg_index += 1
    return chosen


# LOAD JOKES FUNCTION
def load_jokes(jokes_path):
    try:
        with open(jokes_path, "r", encoding="utf-8") as file:
            jokes = [
                [p.strip().lstrip("|").strip() for p in line.strip().split("?", 1)]
                for line in file
                if "?" in line
            ]
        return jokes
    except FileNotFoundError:
        return []


# SHOW JOKE FUNCTION (Displays Setup + cycles setup background)
def show_jokes():
    global current_joke
    set_background_image(get_next_setup_bg())
    if jokes:
        current_joke = random.choice(jokes)
        txtarea.delete("1.0", "end")
        txtarea.insert("1.0", f"Setup: {current_joke[0]}?")
        answer_btn.config(state="normal")
    else:
        txtarea.delete("1.0", "end")
        txtarea.insert("1.0", "Cannot find joke")


# SHOW ANSWER FUNCTION (Displays Punchline + switches to punchline background)
def joke_answer():
    if current_joke:
        set_background_image(punchline_bg_image)
        txtarea.insert(END, f"\n\nAnswer: {current_joke[1]}")
        answer_btn.config(state="disabled")


# INITIALIZING DATA
set_window_icon(small_icon_file)
jokes = load_jokes("randomJokes.txt")

# BACKGROUND CANVAS
bg_canvas = Canvas(root, width=500, height=500, highlightthickness=0, bd=0, bg=bg_dark)
bg_canvas.place(x=0, y=0, width=500, height=500)
set_background_image(main_bg_image)

# GUI HEADER SECTION
header_frame = Frame(bg_canvas, bg=header_bg)
header_frame.place(x=0, y=0, width=500, height=60)
header_label = Label(
    header_frame,
    text="Dad Jokes by Alexa",
    font=("Trebuchet MS", 20, "bold"),
    bg=header_bg,
    fg=header_fg,
    pady=10,
)
header_label.pack()

# TRIGGER BUTTON (Get a Joke)
setup_btn = Button(
    bg_canvas,
    text="Alexa, tell me a Joke",
    font=("Trebuchet MS", 15, "bold"),
    bg=btn_setup_bg,
    fg=btn_setup_fg,
    activebackground="#F59E0B",
    activeforeground=header_fg,
    relief=FLAT,
    cursor="hand2",
    command=show_jokes,
)
setup_btn.place(x=50, y=75, width=400, height=45)

# TEXT DISPLAY AREA SECTION
text_frame = Frame(bg_canvas, bg=bg_dark)
text_frame.place(x=50, y=130, width=400, height=250)

txtarea = Text(
    text_frame,
    wrap=WORD,
    font=("Georgia", 16),
    bg=txt_bg,
    fg=txt_fg,
    padx=12,
    pady=12,
    relief=GROOVE,
    bd=2,
)
txtarea.pack(fill=BOTH, expand=TRUE)

# ANSWER BUTTON (Show the Line)
answer_btn = Button(
    bg_canvas,
    text="Show the LINE",
    font=("Trebuchet MS", 15, "bold"),
    bg=btn_answer_bg,
    fg=btn_answer_fg,
    activebackground="#38BDF8",
    activeforeground="#0F172A",
    disabledforeground="#CBD5E1",
    relief=FLAT,
    cursor="hand2",
    command=joke_answer,
    state="disabled",
)
answer_btn.place(x=50, y=395, width=400, height=45)

# EXIT/QUIT BUTTON (Done?)
quit_btn = Button(
    bg_canvas,
    text="Done?",
    font=("Trebuchet MS", 13, "bold"),
    bg=btn_quit_bg,
    fg=btn_quit_fg,
    activebackground="#475569",
    activeforeground=btn_quit_fg,
    relief=FLAT,
    cursor="hand2",
    command=root.destroy,
)
quit_btn.place(x=175, y=450, width=150, height=35)

# MAIN APPLICATION LOOP
root.mainloop()