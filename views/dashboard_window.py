import tkinter as tk
from datetime import datetime
from pathlib import Path
from tkinter import messagebox, ttk


class DashboardWindow:
    def __init__(self, root, database):
        self.root = root
        self.database = database
        self.selected_product_id = None

        self.root.title("SmartStock Inventory System")
        self.root.geometry("1350x700+0+0")
        self.root.configure(bg="#17232C")
        self.root.minsize(1100, 650)

        self.assets_folder = (
            Path(__file__).resolve().parent.parent / "assets"
        )

        self.create_widgets()
        self.update_date_time()
        self.load_products()

    def create_widgets(self):
        # ==================================================
        # HEADER
        # ==================================================
        inventory_image_path = self.assets_folder / "inventory.png"

        try:
            self.inventory_image = tk.PhotoImage(
                file=str(inventory_image_path)
            )
        except tk.TclError:
            self.inventory_image = None

        self.title_label = tk.Label(
            self.root,
            image=self.inventory_image,
            compound=tk.LEFT,
            text="SMARTSTOCK INVENTORY",
            font=("Times New Roman", 34, "bold"),
            bg="#353E74",
            fg="white",
            anchor="center",
            padx=20
        )
        self.title_label.place(
            x=0,
            y=0,
            relwidth=1,
            height=70
        )

        self.subtitle_label = tk.Label(
            self.root,
            text="",
            font=("Times New Roman", 14, "bold"),
            bg="#4D636D",
            fg="white"
        )
        self.subtitle_label.place(
            x=0,
            y=70,
            relwidth=1,
            height=35
        )

        # ==================================================
        # SEARCH BAR
        # ==================================================
        search_frame = tk.Frame(
            self.root,
            bg="#17232C"
        )
        search_frame.place(
            x=500,
            y=135,
            width=800,
            height=45
        )

        search_label = tk.Label(
            search_frame,
            text="Search:",
            font=("Times New Roman", 12, "bold"),
            bg="#17232C",
            fg="white"
        )
        search_label.pack(
            side=tk.LEFT,
            padx=5
        )

        self.search_entry = tk.Entry(
            search_frame,
            font=("Times New Roman", 12),
            bg="lightyellow",
            width=35
        )
        self.search_entry.pack(
            side=tk.LEFT,
            padx=5,
            ipady=4
        )

        search_button = tk.Button(
            search_frame,
            text="Search",
            font=("Times New Roman", 11, "bold"),
            bg="green",
            fg="white",
            width=10,
            cursor="hand2",
            command=self.search_item
        )
        search_button.pack(
            side=tk.LEFT,
            padx=5
        )

        refresh_button = tk.Button(
            search_frame,
            text="Refresh",
            font=("Times New Roman", 11, "bold"),
            bg="blue",
            fg="white",
            width=10,
            cursor="hand2",
            command=self.refresh_table
        )
        refresh_button.pack(
            side=tk.LEFT,
            padx=5
        )

        # ==================================================
        # PRODUCT INFORMATION
        # ==================================================
        information_frame = tk.LabelFrame(
            self.root,
            text="Product Information",
            font=("Times New Roman", 15, "bold"),
            bg="#17232C",
            fg="white",
            bd=5,
            relief=tk.RIDGE
        )
        information_frame.place(
            x=60,
            y=210,
            width=500,
            height=390
        )

        self.product_entry = self.create_form_field(
            information_frame,
            "Product:",
            row=0
        )

        self.category_entry = self.create_form_field(
            information_frame,
            "Category:",
            row=1
        )

        self.quantity_entry = self.create_form_field(
            information_frame,
            "Quantity:",
            row=2
        )

        self.price_entry = self.create_form_field(
            information_frame,
            "Price:",
            row=3
        )

        # ==================================================
        # PRODUCT BUTTONS
        # ==================================================
        button_frame = tk.Frame(
            information_frame,
            bg="#17232C"
        )
        button_frame.place(
            x=25,
            y=260,
            width=440,
            height=70
        )

        for column in range(4):
            button_frame.grid_columnconfigure(
                column,
                weight=1
            )

        add_button = tk.Button(
            button_frame,
            text="Add",
            font=("Times New Roman", 11, "bold"),
            bg="blue",
            fg="white",
            cursor="hand2",
            command=self.add_item
        )
        add_button.grid(
            row=0,
            column=0,
            padx=5,
            pady=10,
            sticky="ew"
        )

        update_button = tk.Button(
            button_frame,
            text="Update",
            font=("Times New Roman", 11, "bold"),
            bg="blue",
            fg="white",
            cursor="hand2",
            command=self.update_item
        )
        update_button.grid(
            row=0,
            column=1,
            padx=5,
            pady=10,
            sticky="ew"
        )

        delete_button = tk.Button(
            button_frame,
            text="Delete",
            font=("Times New Roman", 11, "bold"),
            bg="blue",
            fg="white",
            cursor="hand2",
            command=self.delete_item
        )
        delete_button.grid(
            row=0,
            column=2,
            padx=5,
            pady=10,
            sticky="ew"
        )

        clear_button = tk.Button(
            button_frame,
            text="Clear",
            font=("Times New Roman", 11, "bold"),
            bg="blue",
            fg="white",
            cursor="hand2",
            command=self.clear_fields
        )
        clear_button.grid(
            row=0,
            column=3,
            padx=5,
            pady=10,
            sticky="ew"
        )

        # ==================================================
        # PRODUCT LIST
        # ==================================================
        list_frame = tk.LabelFrame(
            self.root,
            text="Product List",
            font=("Times New Roman", 15, "bold"),
            bg="#17232C",
            fg="white",
            bd=5,
            relief=tk.RIDGE
        )
        list_frame.place(
            x=590,
            y=210,
            width=700,
            height=390
        )

        scroll_x = tk.Scrollbar(
            list_frame,
            orient=tk.HORIZONTAL
        )

        scroll_y = tk.Scrollbar(
            list_frame,
            orient=tk.VERTICAL
        )

        self.product_table = ttk.Treeview(
            list_frame,
            columns=(
                "ID",
                "Product",
                "Category",
                "Quantity",
                "Price"
            ),
            xscrollcommand=scroll_x.set,
            yscrollcommand=scroll_y.set
        )

        scroll_x.pack(
            side=tk.BOTTOM,
            fill=tk.X
        )

        scroll_y.pack(
            side=tk.RIGHT,
            fill=tk.Y
        )

        scroll_x.config(
            command=self.product_table.xview
        )

        scroll_y.config(
            command=self.product_table.yview
        )

        column_widths = {
            "ID": 60,
            "Product": 180,
            "Category": 150,
            "Quantity": 100,
            "Price": 120
        }

        for column_name, width in column_widths.items():
            self.product_table.heading(
                column_name,
                text=column_name
            )

            self.product_table.column(
                column_name,
                width=width,
                anchor=tk.CENTER
            )

        self.product_table["show"] = "headings"

        self.product_table.pack(
            fill=tk.BOTH,
            expand=True
        )

        self.product_table.bind(
            "<<TreeviewSelect>>",
            self.select_product
        )

        # ==================================================
        # BOTTOM BUTTONS
        # ==================================================
        bottom_frame = tk.Frame(
            self.root,
            bg="#17232C"
        )
        bottom_frame.place(
            x=0,
            y=620,
            relwidth=1,
            height=60
        )

        reports_button = tk.Button(
            bottom_frame,
            text="Reports",
            font=("Times New Roman", 12, "bold"),
            bg="blue",
            fg="white",
            width=12,
            cursor="hand2",
            command=self.open_reports
        )
        reports_button.pack(
            side=tk.LEFT,
            padx=35,
            pady=10
        )

        logout_button = tk.Button(
            bottom_frame,
            text="Logout",
            font=("Times New Roman", 12, "bold"),
            bg="red",
            fg="white",
            width=12,
            cursor="hand2",
            command=self.logout
        )
        logout_button.pack(
            side=tk.RIGHT,
            padx=35,
            pady=10
        )

    def create_form_field(self, parent, label_text, row):
        label = tk.Label(
            parent,
            text=label_text,
            font=("Times New Roman", 12, "bold"),
            bg="#17232C",
            fg="white"
        )
        label.grid(
            row=row,
            column=0,
            padx=15,
            pady=12,
            sticky=tk.W
        )

        entry = tk.Entry(
            parent,
            font=("Times New Roman", 12),
            width=25
        )
        entry.grid(
            row=row,
            column=1,
            padx=10,
            pady=12
        )

        return entry

    def update_date_time(self):
        current_time = datetime.now()

        formatted_time = current_time.strftime(
            "Date: %B %d, %Y          Time: %I:%M:%S %p"
        )

        self.subtitle_label.config(
            text=formatted_time
        )

        self.root.after(
            1000,
            self.update_date_time
        )

    def load_products(self, products=None):
        for item in self.product_table.get_children():
            self.product_table.delete(item)

        if products is None:
            products = self.database.get_all_products()

        for product in products:
            product_id, name, category, quantity, price = product

            self.product_table.insert(
                "",
                tk.END,
                values=(
                    product_id,
                    name,
                    category,
                    quantity,
                    f"{price:.2f}"
                )
            )

    def get_form_data(self):
        name = self.product_entry.get().strip()
        category = self.category_entry.get().strip()
        quantity_text = self.quantity_entry.get().strip()
        price_text = self.price_entry.get().strip()

        if not name or not category or not quantity_text or not price_text:
            messagebox.showwarning(
                "Incomplete Information",
                "Please complete all product fields."
            )
            return None

        try:
            quantity = int(quantity_text)
        except ValueError:
            messagebox.showwarning(
                "Invalid Quantity",
                "Quantity must be a whole number."
            )
            return None

        try:
            price = float(price_text)
        except ValueError:
            messagebox.showwarning(
                "Invalid Price",
                "Price must be a valid number."
            )
            return None

        if quantity < 0:
            messagebox.showwarning(
                "Invalid Quantity",
                "Quantity cannot be negative."
            )
            return None

        if price < 0:
            messagebox.showwarning(
                "Invalid Price",
                "Price cannot be negative."
            )
            return None

        return name, category, quantity, price

    def add_item(self):
        product_data = self.get_form_data()

        if product_data is None:
            return

        name, category, quantity, price = product_data

        self.database.add_product(
            name,
            category,
            quantity,
            price
        )

        messagebox.showinfo(
            "Add Product",
            "Product added successfully."
        )

        self.clear_fields()
        self.load_products()

    def update_item(self):
        if self.selected_product_id is None:
            messagebox.showwarning(
                "Update Product",
                "Please select a product from the table first."
            )
            return

        product_data = self.get_form_data()

        if product_data is None:
            return

        name, category, quantity, price = product_data

        self.database.update_product(
            self.selected_product_id,
            name,
            category,
            quantity,
            price
        )

        messagebox.showinfo(
            "Update Product",
            "Product updated successfully."
        )

        self.clear_fields()
        self.load_products()

    def delete_item(self):
        if self.selected_product_id is None:
            messagebox.showwarning(
                "Delete Product",
                "Please select a product from the table first."
            )
            return

        confirmed = messagebox.askyesno(
            "Delete Product",
            "Are you sure you want to delete this product?"
        )

        if not confirmed:
            return

        self.database.delete_product(
            self.selected_product_id
        )

        messagebox.showinfo(
            "Delete Product",
            "Product deleted successfully."
        )

        self.clear_fields()
        self.load_products()

    def search_item(self):
        keyword = self.search_entry.get().strip()

        if not keyword:
            messagebox.showwarning(
                "Search",
                "Please enter a product name or category."
            )
            return

        products = self.database.search_products(keyword)

        self.load_products(products)

        if not products:
            messagebox.showinfo(
                "Search",
                "No matching products were found."
            )

    def refresh_table(self):
        self.search_entry.delete(0, tk.END)
        self.clear_fields()
        self.load_products()

    def clear_fields(self):
        self.product_entry.delete(0, tk.END)
        self.category_entry.delete(0, tk.END)
        self.quantity_entry.delete(0, tk.END)
        self.price_entry.delete(0, tk.END)

        self.selected_product_id = None

        for selected_item in self.product_table.selection():
            self.product_table.selection_remove(selected_item)

        self.product_entry.focus()

    def select_product(self, event=None):
        selected_items = self.product_table.selection()

        if not selected_items:
            return

        selected_item = selected_items[0]

        values = self.product_table.item(
            selected_item,
            "values"
        )

        if not values:
            return

        self.selected_product_id = int(values[0])

        self.product_entry.delete(0, tk.END)
        self.category_entry.delete(0, tk.END)
        self.quantity_entry.delete(0, tk.END)
        self.price_entry.delete(0, tk.END)

        self.product_entry.insert(0, values[1])
        self.category_entry.insert(0, values[2])
        self.quantity_entry.insert(0, values[3])
        self.price_entry.insert(0, values[4])

    def open_reports(self):
        messagebox.showinfo(
            "Reports",
            "The Report Window will be connected next."
        )

    def logout(self):
        confirmed = messagebox.askyesno(
            "Logout",
            "Are you sure you want to log out?"
        )

        if confirmed:
            self.root.destroy()