import tkinter as tk
from tkinter import messagebox

# Backend functions
def add(nums):
    return sum(nums)

def sub(nums):
    result = nums[0]
    for i in nums[1:]:
        result -= i
    return result

def mul(nums):
    result = 1
    for i in nums:
        result *= i
    return result

def div(nums):
    if 0 in nums[1:]:
        messagebox.showerror("Error", "Division by zero is not allowed")
        return "Error"
    result = nums[0]
    for i in nums[1:]:
        result /= i
    return result

def aver(nums):
    return sum(nums) / len(nums)

def power(nums, exp):
    return [i ** exp for i in nums]

# Function to get numbers from input field
def get_numbers():
    try:
        return list(map(float, entry.get().split()))
    except ValueError:
        messagebox.showerror("Error", "Please enter valid numbers separated by spaces")
        return None

# Function to trigger calculations based on user selection
def calculate(operation):
    nums = get_numbers()
    if nums:
        if operation == "add":
            result.set(add(nums))
        elif operation == "sub":
            result.set(sub(nums))
        elif operation == "mul":
            result.set(mul(nums))
        elif operation == "div":
            result.set(div(nums))
        elif operation == "aver":
            result.set(aver(nums))
        elif operation == "power":
            try:
                exp = int(power_entry.get())
                result.set(power(nums, exp))
            except ValueError:
                messagebox.showerror("Error", "Please enter a valid integer for power")

# GUI setup
root = tk.Tk()
root.title("Simple Calculator")
root.geometry("400x400")

# Heading label
heading = tk.Label(root, text="Simple Calculator", font=("Arial", 16, "bold"))
heading.pack(pady=10)

# Input field for numbers
entry = tk.Entry(root, width=40)
entry.pack(pady=10)

# Input field for power function
power_entry = tk.Entry(root, width=10)
power_entry.pack(pady=5)
power_entry.insert(0, "Enter power")

# Label to display result
result = tk.StringVar()
result_label = tk.Label(root, textvariable=result, font=("Arial", 14))
result_label.pack(pady=10)

# Frame for buttons
btn_frame = tk.Frame(root)
btn_frame.pack()

# Buttons for operations
tk.Button(btn_frame, text="Add", command=lambda: calculate("add")).grid(row=0, column=0, padx=5, pady=5)
tk.Button(btn_frame, text="Subtract", command=lambda: calculate("sub")).grid(row=0, column=1, padx=5, pady=5)
tk.Button(btn_frame, text="Multiply", command=lambda: calculate("mul")).grid(row=0, column=2, padx=5, pady=5)
tk.Button(btn_frame, text="Divide", command=lambda: calculate("div")).grid(row=1, column=0, padx=5, pady=5)
tk.Button(btn_frame, text="Average", command=lambda: calculate("aver")).grid(row=1, column=1, padx=5, pady=5)
tk.Button(btn_frame, text="Power", command=lambda: calculate("power")).grid(row=1, column=2, padx=5, pady=5)

# Exit button
tk.Button(root, text="Exit", command=root.quit).pack(pady=10)

# Run the application
root.mainloop()
