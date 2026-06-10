import tkinter as tk 
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
root = tk.Tk()
root.title("Expense Tracker")
root.geometry("400x300")
title_lable = tk.Label(root, text="Add a new Expense")
amount_entry = tk.Entry(root)
title_lable.pack(pady=10)
amount_entry.pack(pady=5)
root.mainloop()
def handel_add_expense():
    amount_text = amount_entry.get()
    try:
        amount = float(amount_text)
        print(f"Adding expense : {amount}")
        amount_entry.delete(0,tk.END)
    except ValueError:
        print("Please enter a valid number!")
add_button = tk.Button(root , text="Add Expense",command=handel_add_expense)
add_button.pack(pady=10)
