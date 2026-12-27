
import tkinter as tk
from tkinter import messagebox
from datetime import date

# Create main window
root = tk.Tk()
root.title("Age Calculator App")
root.geometry("400x400")
root.resizable(False, False)
root.configure(bg="#EAF2FF")

# Heading
heading = tk.Label(
    root,
    text="AGE CALCULATOR",
    font=("Arial", 20, "bold"),
    bg="#EAF2FF",
    fg="#244A91"
)
heading.pack(pady=18)

subtitle = tk.Label(
    root,
    text="Find out your age in seconds!",
    font=("Arial", 10),
    bg="#EAF2FF",
    fg="#555555"
)
subtitle.pack(pady=2)

# Input frame
frame = tk.Frame(root, bg="#EAF2FF")
frame.pack(pady=15)

# Name input
tk.Label(
    frame, text="Your Name:",
    font=("Arial", 11, "bold"),
    bg="#EAF2FF"
).grid(row=0, column=0, padx=10, pady=9, sticky="w")

name_entry = tk.Entry(frame, font=("Arial", 11), width=19)
name_entry.grid(row=0, column=1, pady=9)

# Date input
tk.Label(
    frame, text="Birth Date:",
    font=("Arial", 11, "bold"),
    bg="#EAF2FF"
).grid(row=1, column=0, padx=10, pady=9, sticky="w")

date_entry = tk.Entry(frame, font=("Arial", 11), width=19)
date_entry.grid(row=1, column=1, pady=9)

# Month input
tk.Label(
    frame, text="Birth Month:",
    font=("Arial", 11, "bold"),
    bg="#EAF2FF"
).grid(row=2, column=0, padx=10, pady=9, sticky="w")

month_entry = tk.Entry(frame, font=("Arial", 11), width=19)
month_entry.grid(row=2, column=1, pady=9)

# Year input
tk.Label(
    frame, text="Birth Year:",
    font=("Arial", 11, "bold"),
    bg="#EAF2FF"
).grid(row=3, column=0, padx=10, pady=9, sticky="w")

year_entry = tk.Entry(frame, font=("Arial", 11), width=19)
year_entry.grid(row=3, column=1, pady=9)


# Calculate age function
def calculate_age():
    name = name_entry.get().strip()

    try:
        day = int(date_entry.get())
        month = int(month_entry.get())
        year = int(year_entry.get())

        if not name:
            messagebox.showwarning("Missing Information",
                                   "Please enter your name.")
            return

        birth_date = date(year, month, day)
        today = date.today()

        if birth_date > today:
            messagebox.showerror("Invalid Date",
                                 "Birth date cannot be in the future!")
            return

        age = today.year - birth_date.year

        if (today.month, today.day) < (
            birth_date.month, birth_date.day
        ):
            age -= 1

        result_label.config(
            text=f"Hello, {name}!\n\n"
                 f"You are {age} years old.\n"
                 f"Have a wonderful day!",
            fg="#244A91"
        )

    except ValueError:
        messagebox.showerror(
            "Invalid Input",
            "Please enter a valid date, month and year."
        )


# Calculate button
calculate_button = tk.Button(
    root,
    text="CALCULATE AGE",
    font=("Arial", 11, "bold"),
    bg="#3768C5",
    fg="white",
    activebackground="#244A91",
    activeforeground="white",
    relief="flat",
    cursor="hand2",
    padx=20,
    pady=9,
    command=calculate_age
)
calculate_button.pack(pady=8)

# Result display
result_label = tk.Label(
    root,
    text="Your age will appear here!",
    font=("Arial", 12, "bold"),
    bg="#EAF2FF",
    fg="#777777",
    justify="center",
    wraplength=350
)
result_label.pack(pady=12)

# Run application
root.mainloop()
