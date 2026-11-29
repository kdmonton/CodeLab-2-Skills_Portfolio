# CodeLab-2-Assessment-1


Here is a complete, simple, and detailed README.md file designed for your GitHub repository. It clearly explains what each program does, how it works, and explicitly lists all the Tkinter widgets and layout managers used in each exercise.

You can copy and paste the Markdown block below directly into your repository's README.md file.


# Python GUI Programming Portfolio

This repository contains three desktop applications built using Python and the **Tkinter** GUI library. These projects showcase fundamental desktop application concepts, including Object-Oriented design, file reading/writing, data manipulation, dynamic screen switching, and custom interface layouts.

---

## 📁 Repository Structure

```
├── 01-MathsQuiz/
│   └── mathquiz.py           # Interactive arithmetic quiz application
│
├── 02-AlexaJokes/
│   ├── jokes.py              # File-based joke generator application
│   └── randomJokes.txt       # Text database containing jokes
│
└── 03-StudentRecordManager/
    ├── student_manager.py    # Academic records dashboard application
    └── studentsMark.txt      # Text database containing student marks
```
# Project Details & Tkinter Features

## 1. Math Quiz Application (`01-MathsQuiz`)

### What It Does
A 10-question math test featuring addition and subtraction problems. Users can select from three difficulty levels (**Easy**, **Moderate**, and **Advanced**), receive real-time score tracking, and view final feedback based on their performance percentage.

### How It Works
The app is structured around an Object-Oriented class (`mathquizs`) to keep track of scores, question counts, and difficulties. Math problems are generated dynamically using `random.randint()`. Input is validated using a `try-except` block to catch non-numeric entries without crashing. Screen transitions are handled seamlessly inside a single window using a `clear_frame()` method that deletes old widgets before loading new ones, paired with a `Canvas` for difficulty-based background visuals, a window icon, and a coordinated color scheme.

### Tkinter Widgets & Tools Used
- **`Tk`**: Creates and configures the main application window (`1200x800`) and sets the window icon.
- **`Canvas`**: Displays background images that change based on the selected difficulty level.
- **`Frame`**: Serves as the primary container for holding and clearing UI pages.
- **`Label`**: Displays titles, question counts, dynamic math problems, and score results.
- **`Button`**: Handles navigation, difficulty selection, screen changes, and answer submission.
- **`Entry`**: Provides a center-aligned text box for the user to type numeric answers.
- **`messagebox`**: Displays a pop-up error dialog (`showerror`) when invalid input is submitted.
- **`font.Font`**: Customizes font families, sizes, and weights for titles and subheadings.
- **Pillow (`PIL.Image`, `ImageTk`)**: Loads and converts background and icon images for Tkinter.
- **`pack()`**: Organizes all widgets vertically on the main container frame.

---

## 2. Alexa Joke Generator (`02-AlexaJokes`)

### What It Does
An interactive "Dad Jokes" app. Clicking a button loads a random setup question into a styled text display. Clicking a second button reveals the punchline.

### How It Works
The program reads an external data file (`randomJokes.txt`) using Python's `open()` function in read mode (`'r'`). It cleans the text and uses `.split('?', 1)` to separate the setup question from the answer. A global variable (`current_joke`) tracks the active joke across multiple button functions, while button state configurations (`state='normal'` and `state='disabled'`) enforce the correct step-by-step user interaction. It also uses `Canvas` for background images across the main, setup, and punchline states, a window icon, a coordinated color palette, `os.path.isfile()` checks, and `try...except` blocks for error handling.

### Tkinter Widgets & Tools Used
- **`Tk`**: Creates the fixed-size main window (`500x500`) and applies the window icon.
- **`Canvas`**: Displays background images for the main screen, setup state, and punchline state.
- **`Frame`**: Divides the app into structured areas and the main workspace.
- **`Label`**: Displays the main header title (*"Dad Jokes by Alexa"*).
- **`Button`**: Triggers setup retrieval, reveals punchlines, and exits the app (`root.destroy`).
- **`Text`**: Displays multi-line joke text with word wrapping (`wrap=WORD`).
- **`.config(state=...)`**: Dynamically enables or disables the punchline button to prevent accidental double-clicks.
- **Pillow (`PIL.Image`, `ImageTk`) & `os.path.isfile()`**: Checks for image files and prepares visuals inside `try...except` blocks.
- **`place()`**: Positions frames, buttons, and text areas at exact X and Y pixel coordinates.
- **`pack()`**: Fills the display frame with the central text box.

---

## 3. Student Record Manager (`03-StudentRecordManager`)

### What It Does
An administrative dashboard that manages student grades. It totals coursework marks and exam scores, calculates overall percentages, assigns letter grades (`A` to `F`), and displays formatted student records.

### How It Works
On startup, the app uses `os.path.exists()` to verify if `studentsMark.txt` exists, automatically creating a default dataset if missing. A `calculate_grade()` method sums coursework and exam marks to assign letter grades. Python's built-in `max()` and `min()` functions locate top and bottom performing students, while a dropdown menu allows instant lookup of individual student profiles. It also applies Bath Spa University's color palette and custom fonts, uses a `Canvas` background (`studentmanagerbg.jpg`) and `.ico` window icon (`studentmanagericon.ico`), and uses `os.path.isfile()` with `try...except` blocks when loading assets and reading records.

### Tkinter Widgets & Tools Used
- **`Tk`**: Creates the main application window (`900x600`) and applies the `.ico` window icon.
- **`Canvas`**: Displays the background image (`studentmanagerbg.jpg`) and holds the main UI container.
- **`Frame`**: Organizes the UI into a left-side control panel and a right-side display area.
- **`Label`**: Displays panel headers, instructions, and section titles.
- **`Button`**: Executes actions like *"View All Students Records"*, *"Show Highest Score"*, and *"Show Lowest Score"*.
- **`OptionMenu` & `StringVar`**: Provides a dropdown selector menu linked to a dynamic string variable to choose students by name.
- **`Text`**: Formats and displays student records inside a large, multi-line view screen.
- **`Scrollbar`**: Connects vertically to the `Text` widget (`yscrollcommand`) to allow smooth scrolling through long reports.
- **`font.Font`**: Sets custom fonts across headers, buttons, labels, and display text.
- **Pillow (`PIL.Image`, `ImageTk`) & `os.path.isfile()`**: Validates and loads image assets with `try...except` error handling.
- **`grid()`**: Aligns buttons, labels, and dropdowns in tidy rows inside the left control panel.
- **`pack()`**: Expands the left and right main frames to fill the application window cleanly.
