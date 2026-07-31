import tkinter as tk
from database import Database

db = Database()

root = tk.Tk()

root.title("SmartStock Inventory System")
root.geometry("1000x600")

root.mainloop()