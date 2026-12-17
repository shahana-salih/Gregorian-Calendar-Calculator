import tkinter as tk
from tkinter import messagebox


def is_leap_year(year):
    return (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)


def calculate_day(date, month, year):
    if month == 1:
        month = 13
        year -= 1
    elif month == 2:
        month = 14
        year -= 1

    K = year % 100
    J = year // 100

    h = (date + (13 * (month + 1)) // 5 + K + (K // 4) +
         (J // 4) + (5 * J)) % 7

    weekdays = ["Saturday", "Sunday", "Monday",
                "Tuesday", "Wednesday", "Thursday", "Friday"]

    return weekdays[h]


def validate_date(date, month, year):
    if month < 1 or month > 12 or date < 1:
        return False

    days_in_month = [31, 29 if is_leap_year(year) else 28, 31, 30, 31, 30,
                     31, 31, 30, 31, 30, 31]

    return date <= days_in_month[month - 1]


def on_calculate():
    try:
        date = int(entry_date.get())
        month = int(entry_month.get())
        year = int(entry_year.get())

        if not validate_date(date, month, year):
            messagebox.showerror("Invalid Input", "Please enter a valid date!")
            return

        weekday = calculate_day(date, month, year)
        leap_status = "Yes" if is_leap_year(year) else "No"

        result_label.config(
            text=f"{date}/{month}/{year}\nDay: {weekday}\nLeap Year: {leap_status}"
        )

    except ValueError:
        messagebox.showerror("Error", "Please enter numeric values only!")


# ================= GUI Setup =================

root = tk.Tk()
root.title("Calendar Calculator")
root.geometry("420x350")
root.config(bg="#1e1e2f")  # Dark background

title_label = tk.Label(
    root,
    text="Modular Arithmetic Calendar",
    font=("Helvetica", 16, "bold"),
    bg="#1e1e2f",
    fg="#00ffcc"
)
title_label.pack(pady=15)

label_style = {"bg": "#1e1e2f", "fg": "white", "font": ("Arial", 11)}

tk.Label(root, text="Enter Date (1-31):", **label_style).pack()
entry_date = tk.Entry(root, bg="#2d2d44", fg="white")
entry_date.pack(pady=5)

tk.Label(root, text="Enter Month (1-12):", **label_style).pack()
entry_month = tk.Entry(root, bg="#2d2d44", fg="white")
entry_month.pack(pady=5)

tk.Label(root, text="Enter Year:", **label_style).pack()
entry_year = tk.Entry(root, bg="#2d2d44", fg="white")
entry_year.pack(pady=5)

calculate_button = tk.Button(
    root,
    text="Calculate",
    bg="#00ffcc",
    fg="black",
    font=("Arial", 11, "bold"),
    command=on_calculate
)
calculate_button.pack(pady=20)

result_label = tk.Label(
    root,
    text="",
    font=("Arial", 12),
    bg="#1e1e2f",
    fg="#ffd700"
)
result_label.pack()

root.mainloop()
