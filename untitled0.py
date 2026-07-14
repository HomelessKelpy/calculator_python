import tkinter as tk
def add(a, b):
    return a + b
def subtract(a, b):
    return a - b
def multiply(a, b):
    return a * b
def divide(a, b):
    if b == 0:
        return "Cannot divide by zero"
    return a / b
def power(a, b):
    result = 1
    for i in range(int(b)):
        result *= a
    return result
def calculate():
    a = float(entry1.get())
    b = float(entry2.get())
    choice = operation.get()
    if choice == "Add":
        answer = add(a, b)
    elif choice == "Subtract":
        answer = subtract(a, b)
    elif choice == "Multiply":
        answer = multiply(a, b)
    elif choice == "Divide":
        answer = divide(a, b)
    elif choice == "Power":
        answer = power(a, b)
    print(answer)
    result_label.config(text = f"Result: {answer:.3f}")
window = tk.Tk()
window.title("Calculator")
window.geometry("400x300")
title = tk.Label(window,text = "Calculator")
title.pack(pady = 10)
firstval = tk.Label(window,text = "First Value")
firstval.pack(pady = 5)
entry1 = tk.Entry(window)
entry1.pack()
secondval = tk.Label(window,text = "Second Value")
secondval.pack(pady = 5)
entry2 = tk.Entry(window)
entry2.pack()
operation = tk.StringVar()
operation.set("Add")
menu = tk.OptionMenu(window,operation,"Add","Subtract","Multiply","Divide","Power")
menu.pack(pady = 10)
button = tk.Button(window,text = "Calculate",command = calculate)
button.pack()
result_label = tk.Label(window,text = "Result:")
result_label.pack()
window.mainloop()