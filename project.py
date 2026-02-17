import tkinter as tk
from tkinter import simpledialog, messagebox


# ------------------ Hello Tkinter ------------------
class MyFirstGUI:
    def __init__(self):
        self.window = tk.Toplevel()
        self.window.title("My First GUI App")
        self.window.geometry("400x300")

        label = tk.Label(
            self.window,
            text="Hello, Tkinter!",
            font=("Arial", 16)
        )
        label.pack(pady=100)



class NameProgram:
    def __init__(self):
        name = simpledialog.askstring("Name Program", "What's your name?")
        if name:
            messagebox.showinfo("Greeting", f"Hello {name}!")
        else:
            messagebox.showwarning("Warning", "You didn't enter your name.")



class Calculator:
    def __init__(self):
        self.window = tk.Toplevel()
        self.window.title("Calculator")
        self.window.geometry("300x300")

        tk.Label(self.window, text="Number 1:").pack()
        self.entry1 = tk.Entry(self.window)
        self.entry1.pack()

        tk.Label(self.window, text="Number 2:").pack()
        self.entry2 = tk.Entry(self.window)
        self.entry2.pack()

        # ปุ่มการคำนวณ
        tk.Button(self.window, text="+", width=5,
                  command=lambda: self.calculate("+")).pack(pady=2)

        tk.Button(self.window, text="-", width=5,
                  command=lambda: self.calculate("-")).pack(pady=2)

        tk.Button(self.window, text="×", width=5,
                  command=lambda: self.calculate("*")).pack(pady=2)

        tk.Button(self.window, text="÷", width=5,
                  command=lambda: self.calculate("/")).pack(pady=2)

        self.result_label = tk.Label(self.window, text="Result: ",
                                     font=("Arial", 12))
        self.result_label.pack(pady=10)

    def calculate(self, operator):
        try:
            num1 = float(self.entry1.get())
            num2 = float(self.entry2.get())

            if operator == "+":
                result = num1 + num2
            elif operator == "-":
                result = num1 - num2
            elif operator == "*":
                result = num1 * num2
            elif operator == "/":
                if num2 == 0:
                    messagebox.showerror("Error", "Cannot divide by zero")
                    return
                result = num1 / num2

            self.result_label.config(text=f"Result: {result}")

        except ValueError:
            messagebox.showerror("Error", "Please enter valid numbers")



class MainMenu:
    def __init__(self, root):
        self.root = root
        self.root.title("Main Project Menu")
        self.root.geometry("300x250")

        tk.Label(root, text="Select Program",
                 font=("Arial", 14)).pack(pady=15)

        tk.Button(root, text="1. Hello Tkinter", width=20,
                  command=self.open_hello).pack(pady=5)

        tk.Button(root, text="2. Name Program", width=20,
                  command=self.open_name).pack(pady=5)

        tk.Button(root, text="3. Calculator", width=20,
                  command=self.open_calculator).pack(pady=5)

        tk.Button(root, text="Exit", width=20,
                  command=root.quit).pack(pady=15)

    def open_hello(self):
        MyFirstGUI()

    def open_name(self):
        NameProgram()

    def open_calculator(self):
        Calculator()


if __name__ == "__main__":
    root = tk.Tk()
    app = MainMenu(root)
    root.mainloop()
