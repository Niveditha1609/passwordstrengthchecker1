import tkinter as tk
from tkinter import messagebox
import re

def check_password_strength(password):
    strength = 0
    remarks = ""

    # Length
    if len(password) >= 8:
        strength += 1
    else:
        remarks += "- At least 8 characters long.\n"

    # Uppercase and lowercase
    if re.search(r'[A-Z]', password) and re.search(r'[a-z]', password):
        strength += 1
    else:
        remarks += "- Use both uppercase and lowercase letters.\n"

    # Digits
    if re.search(r'\d', password):
        strength += 1
    else:
        remarks += "- Include at least one number.\n"

    # Special characters
    if re.search(r'[!@#$%^&*(),.?":{}|<>]', password):
        strength += 1
    else:
        remarks += "- Add special characters (e.g. !, @, #, etc).\n"

    # Common patterns
    common_patterns = ['password', '123', 'qwerty', 'admin']
    if any(p in password.lower() for p in common_patterns):
        remarks += "- Avoid common patterns like '123', 'password', etc.\n"
    else:
        strength += 1

    return strength, remarks

def evaluate_password():
    password = entry.get()
    score, feedback = check_password_strength(password)

    result_text = f"Password Strength: {score}/5\n"

    if score == 5:
        result_text += "✔ Strong Password!"
        result_label.config(fg="green")
    elif score >= 3:
        result_text += "⚠ Moderate Password:\n" + feedback
        result_label.config(fg="orange")
    else:
        result_text += "❌ Weak Password:\n" + feedback
        result_label.config(fg="red")

    result_label.config(text=result_text)

# GUI Setup
window = tk.Tk()
window.title("Password Strength Checker")
window.geometry("450x300")
window.resizable(False, False)

label = tk.Label(window, text="Enter your password:", font=("Arial", 12))
label.pack(pady=10)

entry = tk.Entry(window, show="*", width=30, font=("Arial", 12))
entry.pack(pady=5)

check_button = tk.Button(window, text="Check Strength", command=evaluate_password, font=("Arial", 12))
check_button.pack(pady=10)

result_label = tk.Label(window, text="", font=("Arial", 11), wraplength=400, justify="left")
result_label.pack(pady=10)

window.mainloop()
