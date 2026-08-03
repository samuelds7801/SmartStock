import tkinter as tk
from database import Database
from views.inventory import InventoryView

db = Database()

root = tk.Tk()
root.title("SmartStock Inventory System")
root.geometry("1000x600")

InventoryView(root)

root.mainloop()