import tkinter as tk

from database import Database
from views.login_window import LoginWindow

def main():
    database = Database()

    root = tk.Tk()

    LoginWindow(root, database)

    root.mainloop()

if __name__ == "__main__":
    main()