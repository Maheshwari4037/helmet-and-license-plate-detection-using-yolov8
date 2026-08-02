import tkinter as tk
import os

def image_detection():
    os.system("python detection/image_detect.py")

root = tk.Tk()
root.title("Multi-class Detection")
root.geometry("900x500")


tk.Label(root, text="Multi-class Detection",
         font=("Arial", 18, "bold")).pack(pady=30)

tk.Button(root, text="Image", width=20,
          command=image_detection).pack(pady=20)


tk.Button(root, text="Exit", width=20,
          command=root.quit).pack(pady=20)

root.mainloop()
