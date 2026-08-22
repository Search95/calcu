import tkinter as tk


# -----------------------------
# WINDOW
# -----------------------------

window = tk.Tk()
window.title("Calculator")
window.geometry("360x520")
window.resizable(False, False)
window.configure(bg="#1e1e1e")


# -----------------------------
# DISPLAY
# -----------------------------

display = tk.Entry(
    window,
    font=("Arial", 30),
    bg="#2b2b2b",
    fg="white",
    insertbackground="white",
    justify="right",
    relief="flat",
    bd=0
)

display.pack(
    padx=20,
    pady=(30, 20),
    ipady=15,
    fill="x"
)


# -----------------------------
# FUNCTIONS
# -----------------------------

def add_to_display(value):
    display.insert(tk.END, value)


def clear():
    display.delete(0, tk.END)


def backspace():
    current = display.get()
    display.delete(0, tk.END)
    display.insert(0, current[:-1])


def calculate():
    try:
        expression = display.get()

        # Convert calculator symbols into Python symbols
        expression = expression.replace("×", "*")
        expression = expression.replace("÷", "/")

        result = eval(expression)

        display.delete(0, tk.END)
        display.insert(0, str(result))

    except:
        display.delete(0, tk.END)
        display.insert(0, "Error")


# -----------------------------
# BUTTON AREA
# -----------------------------

button_frame = tk.Frame(
    window,
    bg="#1e1e1e"
)

button_frame.pack(
    padx=15,
    pady=10,
    fill="both",
    expand=True
)


# -----------------------------
# BUTTON FUNCTION
# -----------------------------

def make_button(text, row, column, command, color="#333333"):

    button = tk.Button(
        button_frame,
        text=text,
        font=("Arial", 18, "bold"),
        bg=color,
        fg="white",
        activebackground="#555555",
        activeforeground="white",
        relief="flat",
        bd=0,
        command=command
    )

    button.grid(
        row=row,
        column=column,
        padx=6,
        pady=6,
        sticky="nsew"
    )


# Make rows and columns expand
for i in range(5):
    button_frame.rowconfigure(i, weight=1)

for i in range(4):
    button_frame.columnconfigure(i, weight=1)


# -----------------------------
# BUTTONS
# -----------------------------

# Row 1
make_button(
    "C",
    0, 0,
    clear,
    "#d94f4f"
)

make_button(
    "⌫",
    0, 1,
    backspace,
    "#555555"
)

make_button(
    "÷",
    0, 2,
    lambda: add_to_display("÷"),
    "#d88b32"
)

make_button(
    "×",
    0, 3,
    lambda: add_to_display("×"),
    "#d88b32"
)


# Row 2
make_button(
    "7",
    1, 0,
    lambda: add_to_display("7")
)

make_button(
    "8",
    1, 1,
    lambda: add_to_display("8")
)

make_button(
    "9",
    1, 2,
    lambda: add_to_display("9")
)

make_button(
    "-",
    1, 3,
    lambda: add_to_display("-"),
    "#d88b32"
)


# Row 3
make_button(
    "4",
    2, 0,
    lambda: add_to_display("4")
)

make_button(
    "5",
    2, 1,
    lambda: add_to_display("5")
)

make_button(
    "6",
    2, 2,
    lambda: add_to_display("6")
)

make_button(
    "+",
    2, 3,
    lambda: add_to_display("+"),
    "#d88b32"
)


# Row 4
make_button(
    "1",
    3, 0,
    lambda: add_to_display("1")
)

make_button(
    "2",
    3, 1,
    lambda: add_to_display("2")
)

make_button(
    "3",
    3, 2,
    lambda: add_to_display("3")
)

make_button(
    "=",
    3, 3,
    calculate,
    "#4caf50"
)


# Row 5
make_button(
    "0",
    4, 0,
    lambda: add_to_display("0")
)

make_button(
    ".",
    4, 1,
    lambda: add_to_display(".")
)


# -----------------------------
# START APP
# -----------------------------

window.mainloop()