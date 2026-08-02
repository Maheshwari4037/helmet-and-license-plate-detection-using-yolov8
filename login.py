import tkinter as tk
from tkinter import messagebox
import os

def login():
    username = user_entry.get()
    password = pass_entry.get()

    if username == "admin" and password == "admin":
        root.destroy()
        os.system("python gui/home.py")
    else:
        messagebox.showerror("Error", "Invalid Credentials")

root = tk.Tk()
root.title("Helmet and Number Plate Detection")
root.geometry("900x450")

tk.Label(root, text="FINAL YEAR PROJECT",
         font=("Arial", 20, "bold")).pack(pady=30)

tk.Label(root, text="Username").place(x=200, y=180)
tk.Label(root, text="Password").place(x=200, y=220)

user_entry = tk.Entry(root)
pass_entry = tk.Entry(root, show="*")

user_entry.place(x=300, y=180)
pass_entry.place(x=300, y=220)

tk.Button(root, text="Start System",
          width=15, command=login).place(x=300, y=260)

tk.Button(root, text="Exit",
          width=15, command=root.quit).place(x=300, y=300)

root.mainloop()
