



import tkinter as tk
from tkinter import ttk, messagebox




class RestaurantOrderManagement:


    def __init__(self, root):


        self.root = root
        self.root.title("Restaurant Management App")
        self.root.geometry("800x600")
        self.root.configure(bg="#FFF3E0")
        self.root.resizable(False, False)


        # Menu items and prices
        self.menu_items = {
            "FRIES MEAL": 2,
            "LUNCH MEAL": 2,
            "BURGER MEAL": 3,
            "PIZZA MEAL": 4,
            "CHEESE BURGER": 2.5,
            "DRINKS": 1
        }


        self.exchange_rate = 82


        # Configure styles
        style = ttk.Style()
        style.theme_use("clam")


        style.configure(
            "TFrame",
            background="#FFFFFF"
        )


        style.configure(
            "TLabel",
            background="#FFFFFF",
            foreground="#333333",
            font=("Arial", 12)
        )


        style.configure(
            "TEntry",
            padding=5
        )


        style.configure(
            "TCombobox",
            padding=5
        )


        style.configure(
            "TButton",
            font=("Arial", 12, "bold"),
            padding=8,
            background="#FF7043",
            foreground="white"
        )


        style.map(
            "TButton",
            background=[("active", "#E64A19")]
        )


        # Main frame
        frame = ttk.Frame(root, padding=25)
        frame.place(
            relx=0.5,
            rely=0.5,
            anchor=tk.CENTER
        )


        # Heading
        heading = ttk.Label(
            frame,
            text="RESTAURANT ORDER MANAGEMENT",
            font=("Arial", 20, "bold"),
            foreground="#E65100"
        )
        heading.grid(
            row=0,
            column=0,
            columnspan=3,
            pady=20
        )


        self.menu_labels = {}
        self.menu_quantities = {}


        # Menu heading
        ttk.Label(
            frame,
            text="MENU ITEMS",
            font=("Arial", 13, "bold"),
            foreground="#BF360C"
        ).grid(row=1, column=0, pady=10)


        ttk.Label(
            frame,
            text="QUANTITY",
            font=("Arial", 13, "bold"),
            foreground="#BF360C"
        ).grid(row=1, column=1, pady=10)


        # Menu items
        for i, (item, price) in enumerate(
            self.menu_items.items(), start=2
        ):


            label = ttk.Label(
                frame,
                text=f"{item} (${price}):",
                font=("Arial", 12)
            )


            label.grid(
                row=i,
                column=0,
                padx=15,
                pady=8,
                sticky="w"
            )


            self.menu_labels[item] = label


            quantity_entry = ttk.Entry(
                frame,
                width=10,
                justify="center"
            )


            quantity_entry.grid(
                row=i,
                column=1,
                padx=15,
                pady=8
            )


            self.menu_quantities[item] = quantity_entry


        # Currency selection
        ttk.Label(
            frame,
            text="Select Currency:",
            font=("Arial", 12, "bold")
        ).grid(
            row=8,
            column=0,
            padx=15,
            pady=15
        )


        self.currency_var = tk.StringVar(value="USD")


        currency_dropdown = ttk.Combobox(
            frame,
            textvariable=self.currency_var,
            state="readonly",
            width=15,
            values=("USD", "INR")
        )


        currency_dropdown.grid(
            row=8,
            column=1,
            padx=15,
            pady=15
        )


        self.currency_var.trace_add(
            "write",
            self.update_menu_prices
        )


        # Place Order button
        order_button = ttk.Button(
            frame,
            text="PLACE ORDER",
            command=self.place_order
        )


        order_button.grid(
            row=9,
            column=0,
            columnspan=3,
            pady=20
        )


    # Update menu prices
    def update_menu_prices(self, *args):


        currency = self.currency_var.get()


        symbol = "₹" if currency == "INR" else "$"


        rate = self.exchange_rate if currency == "INR" else 1


        for item, label in self.menu_labels.items():


            price = self.menu_items[item] * rate


            label.config(
                text=f"{item} ({symbol}{price:g}):"
            )


    # Place order
    def place_order(self):


        total_cost = 0


        order_summary = "ORDER SUMMARY\n\n"


        currency = self.currency_var.get()


        symbol = "₹" if currency == "INR" else "$"


        rate = self.exchange_rate if currency == "INR" else 1


        for item, entry in self.menu_quantities.items():


            quantity_text = entry.get().strip()


            if not quantity_text:
                continue


            try:
                quantity = int(quantity_text)


                if quantity < 0:
                    raise ValueError


            except ValueError:
                messagebox.showerror(
                    "Invalid Quantity",
                    f"Please enter a valid positive quantity for {item}."
                )
                return


            price = self.menu_items[item] * rate


            cost = quantity * price


            total_cost += cost


            if quantity > 0:


                order_summary += (
                    f"{item}: {quantity} x "
                    f"{symbol}{price:g} = "
                    f"{symbol}{cost:g}\n"
                )


        if total_cost > 0:


            order_summary += (
                f"\nTOTAL COST: {symbol}{total_cost:g}"
            )


            messagebox.showinfo(
                "Order Placed Successfully",
                order_summary
            )


        else:


            messagebox.showerror(
                "Error",
                "Please order at least one item."
            )




# Main program
if __name__ == "__main__":


    root = tk.Tk()


    app = RestaurantOrderManagement(root)


    root.mainloop()


