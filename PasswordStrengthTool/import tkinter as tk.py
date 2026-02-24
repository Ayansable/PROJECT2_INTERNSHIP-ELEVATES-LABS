import tkinter as tk
from zxcvbn import zxcvbn

def check_strength():
    password = entry.get()
    result = zxcvbn(password)
    score = result['score']
    result_label.config(text=f"Strength Score: {score}/4")

# Create window
root = tk.Tk()
root.title("Password Strength Analyzer")
root.geometry("400x300")

# Label
tk.Label(root, text="Enter Password:", font=("Arial", 12)).pack(pady=10)

# Entry box
entry = tk.Entry(root, width=30, show="*")
entry.pack()

# Button
tk.Button(root, text="Check Strength", command=check_strength).pack(pady=10)

# Result label
result_label = tk.Label(root, text="")
result_label.pack(pady=10)

root.mainloop()
