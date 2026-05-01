import tkinter as tk
from tkinter import messagebox

def calculate():
    try:
        a = float(entry1.get())
        b = float(entry2.get())
        result = a + b
        output.set(str(result))
    except ValueError:
        messagebox.showerror("Error", "Please enter valid numbers")

root = tk.Tk()
root.title("Sum Calculator")

# Center the window and make it larger
screen_width = root.winfo_screenwidth()
screen_height = root.winfo_screenheight()
window_width = 500
window_height = 300
x = (screen_width - window_width) // 2
y = (screen_height - window_height) // 2
root.geometry(f"{window_width}x{window_height}+{x}+{y}")
root.resizable(False, False)

entry1 = tk.Entry(root)
entry2 = tk.Entry(root)
output = tk.StringVar()
output_label = tk.Label(root, textvariable=output)
button = tk.Button(root, text="Calculate", command=calculate)

# Layout
entry1.pack()
entry2.pack()
button.pack()
output_label.pack()

root.mainloop()