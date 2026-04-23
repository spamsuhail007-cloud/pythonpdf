import tkinter as tk
from tkinter import filedialog, messagebox
import threading
import pikepdf


def browse_file():
    file_path = filedialog.askopenfilename(filetypes=[("PDF Files", "*.pdf")])
    if file_path:
        pdf_path_var.set(file_path)


def try_passwords(pdf_path, prefix, start=1940, end=2026):
    for year in range(start, end + 1):
        password = f"{prefix}{year}"
        status_var.set(f"Trying: {password}")
        root.update_idletasks()

        try:
            with pikepdf.open(pdf_path, password=password):
                status_var.set(f"[SUCCESS] Password: {password}")
                messagebox.showinfo("Success", f"Password found: {password}")
                return
        except pikepdf.PasswordError:
            continue

    status_var.set("Password not found")
    messagebox.showwarning("Result", "Password not found in range.")


def start_cracking():
    pdf_path = pdf_path_var.get()
    prefix = prefix_var.get().strip().upper()

    if not pdf_path:
        messagebox.showerror("Error", "Please select a PDF file")
        return

    if len(prefix) != 4 or not prefix.isalpha():
        messagebox.showerror("Error", "Prefix must be 4 uppercase letters")
        return

    # Run in separate thread so GUI doesn't freeze
    threading.Thread(target=try_passwords, args=(pdf_path, prefix), daemon=True).start()


# GUI setup
root = tk.Tk()
root.title("PDF Password Cracker (Simple)")
root.geometry("500x250")

pdf_path_var = tk.StringVar()
prefix_var = tk.StringVar()
status_var = tk.StringVar(value="Idle")

# Layout
tk.Label(root, text="PDF File:").pack(pady=5)
tk.Entry(root, textvariable=pdf_path_var, width=50).pack()
tk.Button(root, text="Browse", command=browse_file).pack(pady=5)

tk.Label(root, text="4-Letter Prefix:").pack(pady=5)
tk.Entry(root, textvariable=prefix_var).pack()

tk.Button(root, text="Start", command=start_cracking, bg="green", fg="white").pack(pady=10)

tk.Label(root, textvariable=status_var, wraplength=400).pack(pady=10)

root.mainloop()