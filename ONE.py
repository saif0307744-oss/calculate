import tkinter as tk
from tkinter import messagebox

# Calculator functions
def add(x, y):
    return x + y

def subtract(x, y):
    return x - y

def multiply(x, y):
    return x * y

def divide(x, y):
    if y == 0:
        return "Error: Division by zero"
    return x / y

# Button click handler
def calculate():
    try:
        num1 = float(entry_num1.get())
        num2 = float(entry_num2.get())
        operation = operation_var.get()

        if operation == "Add":
            result = add(num1, num2)
        elif operation == "Subtract":
            result = subtract(num1, num2)
        elif operation == "Multiply":
            result = multiply(num1, num2)
        elif operation == "Divide":
            result = divide(num1, num2)

        result_label.config(text=f"Result: {result}")

    except ValueError:
        messagebox.showerror("Input Error", "Please enter valid numbers")

# Main window
root = tk.Tk()
root.title("Simple Calculator")
root.geometry("300x350")
root.resizable(False, False)

# Title
tk.Label(root, text="Simple Calculator", font=("Arial", 16, "bold")).pack(pady=10)

# First number
tk.Label(root, text="First Number").pack()
entry_num1 = tk.Entry(root)
entry_num1.pack(pady=5)

# Second number
tk.Label(root, text="Second Number").pack()
entry_num2 = tk.Entry(root)
entry_num2.pack(pady=5)

# Operation dropdown
tk.Label(root, text="Select Operation").pack()
operation_var = tk.StringVar()
operation_var.set("Add")

operations = ["Add", "Subtract", "Multiply", "Divide"]
tk.OptionMenu(root, operation_var, *operations).pack(pady=5)

# Calculate button
tk.Button(
    root,
    text="Calculate",
    command=calculate,
    bg="#0a58ca",
    fg="white",
    width=15
).pack(pady=15)

# Result label
result_label = tk.Label(root, text="Result: ", font=("Arial", 12, "bold"))
result_label.pack(pady=10)

# Run app
root.mainloop()
