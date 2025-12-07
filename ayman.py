
import tkinter as tk
from tkinter import messagebox

def on_button_click():
    name = entry.get()
    if name:
        messagebox.showinfo("Greeting", f"أهلاً يا {name} — أهلاً بك في Ayman Faisal Ahmed App!")
    else:
        messagebox.showwarning("Warning", "فضلاً أدخل اسمك أولاً")

# إنشاء نافذة الرئيسية
root = tk.Tk()
root.title("Ayman Faisal Ahmed App")
root.geometry("300x150")

# مكوّنات الواجهة
label = tk.Label(root, text="Enter your name :")
label.pack(pady=10)

entry = tk.Entry(root, width=30)
entry.pack()

button = tk.Button(root, text="Press", command=on_button_click)
button.pack(pady=10)

# تشغيل الـ GUI
root.mainloop()
