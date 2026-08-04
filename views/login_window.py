import tkinter as tk
from tkinter import messagebox

class LoginWindow:

    def __init__(self, root, database):

        self.root = root
        self.database = database
        self.root.title("SmartStock Inventory System")
        self.root.geometry("1000x600")
        self.root.resizable(False, False)

        # Credentials
        self.correct_username = "admin"
        self.correct_password = "admin123"

        # Login Attempts
        self.attempts = 0
        self.locked = False
        self.remaining_time = 120

        # HEADER
       
        header = tk.Frame(root, bg="#3D467E", height=90)
        header.pack(fill="x")

        title = tk.Label(
            header,
            text="SMARTSTOCK INVENTORY SYSTEM",
            font=("Times New Roman", 26, "bold"),
            bg="#3D467E",
            fg="white"
        )
        title.pack(pady=20)

        # =====================
        # BODY
        # =====================
        body = tk.Frame(root, bg="#0B1D2A")
        body.pack(fill="both", expand=True)

        login_frame = tk.LabelFrame(
            body,
            text="Login Account",
            font=("Times New Roman", 14, "bold"),
            bg="#0B1D2A",
            fg="white",
            bd=3
        )

        login_frame.place(
            relx=0.5,
            rely=0.45,
            anchor="center",
            width=450,
            height=280
        )

        # Username
        tk.Label(
            login_frame,
            text="Username:",
            font=("Times New Roman", 12, "bold"),
            bg="#0B1D2A",
            fg="white"
        ).place(x=40, y=40)

        self.txt_username = tk.Entry(
            login_frame,
            font=("Arial", 11),
            width=25
        )
        self.txt_username.place(x=150, y=40)

        # Password
        tk.Label(
            login_frame,
            text="Password:",
            font=("Times New Roman", 12, "bold"),
            bg="#0B1D2A",
            fg="white"
        ).place(x=40, y=90)

        self.txt_password = tk.Entry(
            login_frame,
            font=("Arial", 11),
            width=25,
            show="*"
        )
        self.txt_password.place(x=150, y=90)

        # Show Password
        self.show_password = tk.BooleanVar()

        tk.Checkbutton(
            login_frame,
            text="Show Password",
            variable=self.show_password,
            command=self.toggle_password,
            bg="#0B1D2A",
            fg="white",
            selectcolor="#0B1D2A",
            activebackground="#0B1D2A",
            activeforeground="white"
        ).place(x=150, y=125)

        # Countdown Label
        self.lbl_countdown = tk.Label(
            login_frame,
            text="",
            font=("Arial", 10, "bold"),
            bg="#0B1D2A",
            fg="yellow"
        )
        self.lbl_countdown.place(x=150, y=155)

        # Buttons
        btn_login = tk.Button(
            login_frame,
            text="LOGIN",
            width=12,
            bg="blue",
            fg="white",
            font=("Arial", 10, "bold"),
            command=self.login
        )
        btn_login.place(x=90, y=200)

        btn_clear = tk.Button(
            login_frame,
            text="CLEAR",
            width=12,
            bg="blue",
            fg="white",
            font=("Arial", 10, "bold"),
            command=self.clear_fields
        )
        btn_clear.place(x=240, y=200)

        self.btn_login = btn_login

        # Footer
        footer = tk.Label(
            body,
            text="SmartStock Inventory System",
            font=("Arial", 9),
            bg="#0B1D2A",
            fg="white"
        )
        footer.pack(side="bottom", pady=10)

    
    # FUNCTIONS
   
    def toggle_password(self):

        if self.show_password.get():
            self.txt_password.config(show="")
        else:
            self.txt_password.config(show="*")

    def clear_fields(self):

        self.txt_username.delete(0, tk.END)
        self.txt_password.delete(0, tk.END)

    def login(self):

        if self.locked:
            messagebox.showwarning(
                "Account Locked",
                "Wait for 2 minutes to log in again."
            )
            return

        username = self.txt_username.get()
        password = self.txt_password.get()

        if username == self.correct_username and password == self.correct_password:

            self.attempts = 0

            messagebox.showinfo(
                "Login Successful",
                f"Welcome {username}"
            )

            # OPEN DASHBOARD
            from views.dashboard_window import DashboardWindow

            for widget in self.root.winfo_children():
                widget.destroy()

            DashboardWindow(
                self.root,
                self.database
            )
        else:

            self.attempts += 1

            if self.attempts >= 3:

                self.locked = True
                self.btn_login.config(state="disabled")

                messagebox.showerror(
                    "Account Locked",
                    "Wait for 2 minutes to log in again."
                )

                self.start_countdown()

            else:

                messagebox.showerror(
                    "Login Failed",
                    "Email or Password Incorrect"
                )

    def start_countdown(self):

        if self.remaining_time > 0:

            mins = self.remaining_time // 60
            secs = self.remaining_time % 60

            self.lbl_countdown.config(
                text=f"Try Again In: {mins:02d}:{secs:02d}"
            )

            self.remaining_time -= 1

            self.root.after(
                1000,
                self.start_countdown
            )

        else:

            self.locked = False
            self.attempts = 0
            self.remaining_time = 120

            self.btn_login.config(state="normal")
            self.lbl_countdown.config(text="")

            messagebox.showinfo(
                "Notification",
                "You may now login again."
            )