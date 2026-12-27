
import tkinter as tk
from tkinter import messagebox

# Create the main window
root = tk.Tk()
root.title("Getting Started with Widgets")
root.geometry("400x300")
root.resizable(False, False)

# Set background color
root.configure(bg="#EAF2F8")

# Heading label
heading = tk.Label(
    root,
    text="Multiplication Calculator",
    font=("Arial", 16, "bold"),
    bg="#EAF2F8",
    fg="#1A5276"
)
heading.pack(pady=10)

# Description label
description = tk.Label(
    root,
    text="Enter two numbers to calculate their product.",
    font=("Arial", 9),
    bg="#EAF2F8",
    fg="#333333"
)
description.pack(pady=5)

# First number label
label1 = tk.Label(
    root,
    text="Enter First Number:",
    font=("Arial", 10),
    bg="#EAF2F8"
)
label1.pack()

# First number entry
entry1 = tk.Entry(root, font=("Arial", 11), width=25)
entry1.pack(pady=5)

# Second number label
label2 = tk.Label(
    root,
    text="Enter Second Number:",
    font=("Arial", 10),
    bg="#EAF2F8"
)
label2.pack()

# Second number entry
entry2 = tk.Entry(root, font=("Arial", 11), width=25)
entry2.pack(pady=5)

# Function to calculate product
def calculate_product():
    try:
        num1 = float(entry1.get())
        num2 = float(entry2.get())

        product = num1 * num2

        result_box.delete("1.0", tk.END)
        result_box.insert(tk.END, f"Product = {product:g}")

    except ValueError:
        messagebox.showerror(
            "Invalid Input",
            "Please enter valid numbers in both boxes."
        )

# Calculate button
calculate_button = tk.Button(
    root,
    text="Calculate Product",
    font=("Arial", 10, "bold"),
    bg="#3498DB",
    fg="white",
    activebackground="#21618C",
    command=calculate_product
)
calculate_button.pack(pady=8)

# Result text box
result_box = tk.Text(
    root,
    height=2,
    width=30,
    font=("Arial", 11),
    bg="white"
)
result_box.pack(pady=5)

# Run the application
root.mainloop()
