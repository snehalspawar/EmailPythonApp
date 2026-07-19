import os
import sys
import tkinter as tk
from tkinter import messagebox, ttk

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, SCRIPT_DIR)

from EmailValidate import validate_emails


class EmailValidationGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Email Validation GUI")
        self.root.geometry("650x450")
        self.root.resizable(False, False)

        title = ttk.Label(root, text="Validate Email Addresses", font=("Segoe UI", 16, "bold"))
        title.pack(pady=(15, 10))

        instruction = ttk.Label(
            root,
            text="Enter one or more email addresses separated by semicolons (;)",
            font=("Segoe UI", 10),
        )
        instruction.pack(pady=(0, 10))

        self.input_text = tk.Text(root, height=8, width=70, wrap="word")
        self.input_text.pack(padx=20, pady=5)

        button_frame = ttk.Frame(root)
        button_frame.pack(pady=10)

        validate_btn = ttk.Button(button_frame, text="Validate", command=self.validate_emails)
        validate_btn.grid(row=0, column=0, padx=5)

        clear_btn = ttk.Button(button_frame, text="Clear", command=self.clear_fields)
        clear_btn.grid(row=0, column=1, padx=5)

        results_label = ttk.Label(root, text="Results", font=("Segoe UI", 11, "bold"))
        results_label.pack(pady=(10, 5))

        self.results_text = tk.Text(root, height=12, width=70, wrap="word", state="disabled")
        self.results_text.pack(padx=20, pady=5)

    def validate_emails(self):
        email_input = self.input_text.get("1.0", "end").strip()
        if not email_input:
            messagebox.showwarning("Input Required", "Please enter at least one email address.")
            return

        results = validate_emails(email_input)

        self.results_text.config(state="normal")
        self.results_text.delete("1.0", tk.END)

        for email, is_valid in results.items():
            status = "Valid" if is_valid else "Invalid"
            self.results_text.insert(tk.END, f"{email}: {status}\n")

        self.results_text.config(state="disabled")

    def clear_fields(self):
        self.input_text.delete("1.0", tk.END)
        self.results_text.config(state="normal")
        self.results_text.delete("1.0", tk.END)
        self.results_text.config(state="disabled")


if __name__ == "__main__":
    root = tk.Tk()
    EmailValidationGUI(root)
    root.mainloop()
