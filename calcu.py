import tkinter as tk

# Function to update expression
def press(key):
    entry_var.set(entry_var.get() + str(key))

# Function to clear all
def clear():
    entry_var.set("")

# Function to delete last character
def backspace():
    entry_var.set(entry_var.get()[:-1])

# Function to evaluate expression
def calculate():
    try:
        result = str(eval(entry_var.get()))
        entry_var.set(result)
    except:
        entry_var.set("Error")

# Main window
root = tk.Tk()
root.title("Calculator")
root.geometry("300x420")
root.resizable(False, False)

entry_var = tk.StringVar()

# Display
entry = tk.Entry(root, textvariable=entry_var, font=("Arial", 20), bd=10, relief="sunken", justify="right")
entry.pack(fill="both", ipadx=8, ipady=15, padx=10, pady=10)

# Button frame
frame = tk.Frame(root)
frame.pack()

# Button layout (C + ⌫ + = in grid)
buttons = [
    ('C', '⌫', '', '/'),
    ('7', '8', '9', '*'),
    ('4', '5', '6', '-'),
    ('1', '2', '3', '+'),
    ('0', '.', '=', ''),
]

# Create buttons
for r, row in enumerate(buttons):
    for c, char in enumerate(row):
        if char == "":
            continue  # skip empty slots
        elif char == "=":
            b = tk.Button(frame, text=char, width=5, height=5, font=("Arial", 16),
                          bg="#0078D7", fg="white", command=calculate)
            b.grid(row=r, column=c, padx=5, pady=5, rowspan=2, sticky="nsew")
        elif char == "C":
            b = tk.Button(frame, text=char, width=5, height=2, font=("Arial", 16),
                          bg="red", fg="white", command=clear)
            b.grid(row=r, column=c, padx=5, pady=5)
        elif char == "⌫":
            b = tk.Button(frame, text=char, width=5, height=2, font=("Arial", 16),
                          bg="orange", fg="black", command=backspace)
            b.grid(row=r, column=c, padx=5, pady=5)
        else:
            b = tk.Button(frame, text=char, width=5, height=2, font=("Arial", 16),
                          command=lambda ch=char: press(ch))
            b.grid(row=r, column=c, padx=5, pady=5)

root.mainloop()
