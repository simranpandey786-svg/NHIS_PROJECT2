import tkinter as tk
import math

root = tk.Tk()
root.title("Scientific Calculator")
root.geometry("400x550")
root.configure(bg="#1e1e1e")

# Display
entry = tk.Entry(root, font=("Segoe UI", 22), bg="#2d2d2d", fg="white",
                 bd=0, justify="right")
entry.pack(fill="both", padx=10, pady=20, ipady=15)

# Functions
def click(value):
    entry.insert(tk.END, str(value))

def clear():
    entry.delete(0, tk.END)

def backspace():
    entry.delete(len(entry.get())-1)

def calculate():
    try:
        result = eval(entry.get())
        entry.delete(0, tk.END)
        entry.insert(0, str(result))
    except:
        entry.delete(0, tk.END)
        entry.insert(0, "Error")

# Scientific Functions
def sin():
    try:
        value = float(entry.get())
        entry.delete(0, tk.END)
        entry.insert(0, str(math.sin(math.radians(value))))
    except:
        entry.insert(0, "Error")

def cos():
    try:
        value = float(entry.get())
        entry.delete(0, tk.END)
        entry.insert(0, str(math.cos(math.radians(value))))
    except:
        entry.insert(0, "Error")

def tan():
    try:
        value = float(entry.get())
        entry.delete(0, tk.END)
        entry.insert(0, str(math.tan(math.radians(value))))
    except:
        entry.insert(0, "Error")

def log():
    try:
        value = float(entry.get())
        entry.delete(0, tk.END)
        entry.insert(0, str(math.log10(value)))
    except:
        entry.insert(0, "Error")

def sqrt():
    try:
        value = float(entry.get())
        entry.delete(0, tk.END)
        entry.insert(0, str(math.sqrt(value)))
    except:
        entry.insert(0, "Error")

def power():
    click("**")

# Button creator
def btn(text, row, col, cmd, bg="#333"):
    b = tk.Button(frame, text=text, command=cmd, bg=bg, fg="white",
                  font=("Segoe UI", 12), bd=0)
    b.grid(row=row, column=col, sticky="nsew", padx=5, pady=5)

# Frame
frame = tk.Frame(root, bg="#1e1e1e")
frame.pack(expand=True, fill="both")

for i in range(6):
    frame.rowconfigure(i, weight=1)
for j in range(5):
    frame.columnconfigure(j, weight=1)

# Buttons
btn("C",0,0,clear,"#ff5c5c")
btn("⌫",0,1,backspace,"#ff5c5c")
btn("(",0,2,lambda: click("("))
btn(")",0,3,lambda: click(")"))
btn("/",0,4,lambda: click("/"),"#ff9f43")

btn("7",1,0,lambda: click(7))
btn("8",1,1,lambda: click(8))
btn("9",1,2,lambda: click(9))
btn("*",1,3,lambda: click("*"),"#ff9f43")
btn("sin",1,4,sin,"#6c5ce7")

btn("4",2,0,lambda: click(4))
btn("5",2,1,lambda: click(5))
btn("6",2,2,lambda: click(6))
btn("-",2,3,lambda: click("-"),"#ff9f43")
btn("cos",2,4,cos,"#6c5ce7")

btn("1",3,0,lambda: click(1))
btn("2",3,1,lambda: click(2))
btn("3",3,2,lambda: click(3))
btn("+",3,3,lambda: click("+"),"#ff9f43")
btn("tan",3,4,tan,"#6c5ce7")

btn("0",4,0,lambda: click(0))
btn(".",4,1,lambda: click("."))
btn("^",4,2,power)
btn("=",4,3,calculate,"#00c853")
btn("log",4,4,log,"#00b894")

btn("√",5,0,sqrt,"#00b894")

root.mainloop()