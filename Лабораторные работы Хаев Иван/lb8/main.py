import threading
import tkinter as tk
from tkinter import ttk, messagebox

import requests

API = "https://open.er-api.com/v6/latest/{base}"

CURRENCIES = ["USD", "EUR", "RUB", "GBP", "JPY", "CNY", "KZT", "UAH"]


def fetch_rates(base):
    r = requests.get(API.format(base=base), timeout=10)
    r.raise_for_status()
    data = r.json()
    if data.get("result") != "success":
        raise RuntimeError(data.get("error-type", "api error"))
    return data["rates"]


class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Currency Converter")
        self.geometry("380x220")
        self.resizable(False, False)
        self.rates = {}
        self.build()

    def build(self):
        frm = ttk.Frame(self, padding=16)
        frm.pack(fill="both", expand=True)

        self.amount_var = tk.StringVar(value="100")
        self.from_var = tk.StringVar(value="USD")
        self.to_var = tk.StringVar(value="EUR")
        self.result_var = tk.StringVar(value="—")

        ttk.Label(frm, text="Amount:").grid(row=0, column=0, sticky="w", pady=6)
        ttk.Entry(frm, textvariable=self.amount_var).grid(row=0, column=1, sticky="ew")

        ttk.Label(frm, text="From:").grid(row=1, column=0, sticky="w", pady=6)
        ttk.Combobox(frm, textvariable=self.from_var, values=CURRENCIES,
                     state="readonly").grid(row=1, column=1, sticky="ew")

        ttk.Label(frm, text="To:").grid(row=2, column=0, sticky="w", pady=6)
        ttk.Combobox(frm, textvariable=self.to_var, values=CURRENCIES,
                     state="readonly").grid(row=2, column=1, sticky="ew")

        self.convert_btn = ttk.Button(frm, text="Convert", command=self.convert)
        self.convert_btn.grid(row=3, column=0, columnspan=2, pady=10, sticky="ew")

        ttk.Label(frm, textvariable=self.result_var, font=("TkDefaultFont", 14)).grid(
            row=4, column=0, columnspan=2, pady=6
        )

        frm.columnconfigure(1, weight=1)

    def convert(self):
        try:
            amount = float(self.amount_var.get().replace(",", "."))
        except ValueError:
            messagebox.showerror("Error", "Invalid amount")
            return
        base = self.from_var.get()
        target = self.to_var.get()
        self.convert_btn.config(state="disabled")
        self.result_var.set("loading...")
        threading.Thread(target=self._worker, args=(amount, base, target), daemon=True).start()

    def _worker(self, amount, base, target):
        try:
            rates = fetch_rates(base)
            rate = rates[target]
            result = amount * rate
            self.after(0, self._done, f"{result:,.2f} {target}")
        except Exception as e:
            self.after(0, self._fail, str(e))

    def _done(self, text):
        self.convert_btn.config(state="normal")
        self.result_var.set(text)

    def _fail(self, msg):
        self.convert_btn.config(state="normal")
        self.result_var.set("—")
        messagebox.showerror("Error", msg)


if __name__ == "__main__":
    App().mainloop()