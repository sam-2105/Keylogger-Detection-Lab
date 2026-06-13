import tkinter as tk

root = tk.Tk()
root.title("Calculator")

entry = tk.Entry(root)
entry.pack()

def calculate():
try:
result = eval(entry.get())
output.config(text=f"Result: {result}")
except:
output.config(text="Invalid Expression")

button = tk.Button(root, text="Calculate", command=calculate)
button.pack()

output = tk.Label(root, text="")
output.pack()

root.mainloop()
