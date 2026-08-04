import tkinter as tk

from database import Database
from views.dashboard_window import DashboardWindow


def main():
    database = Database()

    root = tk.Tk()

    DashboardWindow(
        root,
        database
    )

    root.mainloop()


if __name__ == "__main__":
    main()