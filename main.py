import tkinter as tk

#from database import Database
from views.dashboard_window import DashboardWindow


def main():
    # Prepare the database.
    #db = Database()

    # Create the main Tkinter window.
    root = tk.Tk()

    # Open the dashboard.
    DashboardWindow(root)

    # Keep the application running.
    root.mainloop()


if __name__ == "__main__":
    main()