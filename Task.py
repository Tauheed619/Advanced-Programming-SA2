
import tkinter as tk
from tkinter import ttk, messagebox
import urllib.request
import json


class CurrencyConverter:
    def __init__(self, root):
        self.root = root
        self.root.title("Currency Converter")
        self.root.geometry("450x300")
        self.root.resizable(False, False)

        self.currencies = [
            "USD", "EUR", "GBP", "JPY", "AUD",
            "CAD", "CHF", "INR", "AED", "PKR"
        ]

        self.create_gui()

    def create_gui(self):

        title = tk.Label(
            self.root,
            text="Currency Converter",
            font=("Arial", 16, "bold")
        )
        title.pack(pady=10)

        frame = tk.Frame(self.root)
        frame.pack(pady=10)

        tk.Label(frame, text="From Currency").grid(
            row=0, column=0, padx=10, pady=5
        )

        tk.Label(frame, text="To Currency").grid(
            row=1, column=0, padx=10, pady=5
        )

        tk.Label(frame, text="Amount").grid(
            row=2, column=0, padx=10, pady=5
        )

        self.from_currency = ttk.Combobox(
            frame,
            values=self.currencies,
            state="readonly"
        )
        self.from_currency.grid(row=0, column=1)
        self.from_currency.set("USD")

        self.to_currency = ttk.Combobox(
            frame,
            values=self.currencies,
            state="readonly"
        )
        self.to_currency.grid(row=1, column=1)
        self.to_currency.set("EUR")

        self.amount_entry = tk.Entry(frame)
        self.amount_entry.grid(row=2, column=1)

        self.result_label = tk.Label(
            self.root,
            text="",
            font=("Arial", 12, "bold")
        )
        self.result_label.pack(pady=10)

        button_frame = tk.Frame(self.root)
        button_frame.pack(pady=10)

        tk.Button(
            button_frame,
            text="Convert",
            width=12,
            command=self.convert
        ).grid(row=0, column=0, padx=5)

        tk.Button(
            button_frame,
            text="Swap",
            width=12,
            command=self.swap
        ).grid(row=0, column=1, padx=5)

        tk.Button(
            button_frame,
            text="Clear",
            width=12,
            command=self.clear
        ).grid(row=0, column=2, padx=5)

    def convert(self):

        try:
            amount = float(self.amount_entry.get())
        except ValueError:
            messagebox.showerror(
                "Input Error",
                "Please enter a valid amount."
            )
            return

        base = self.from_currency.get()
        target = self.to_currency.get()

        try:
            url = f"https://open.er-api.com/v6/latest/{base}"

            with urllib.request.urlopen(url) as response:
                data = json.loads(
                    response.read().decode("utf-8")
                )

            if "rates" not in data:
                messagebox.showerror(
                    "API Error",
                    "Unable to retrieve exchange rates."
                )
                return

            rate = data["rates"].get(target)

            if rate is None:
                messagebox.showerror(
                    "Currency Error",
                    "Selected currency not found."
                )
                return

            converted = amount * rate

            self.result_label.config(
                text=f"{amount:.2f} {base} = {converted:.2f} {target}"
            )

        except Exception as e:
            messagebox.showerror(
                "Error",
                f"Conversion failed:\n{e}"
            )

    def swap(self):

        from_curr = self.from_currency.get()
        to_curr = self.to_currency.get()

        self.from_currency.set(to_curr)
        self.to_currency.set(from_curr)

    def clear(self):

        self.amount_entry.delete(0, tk.END)
        self.result_label.config(text="")


if __name__ == "__main__":

    root = tk.Tk()
    app = CurrencyConverter(root)
    root.mainloop()

