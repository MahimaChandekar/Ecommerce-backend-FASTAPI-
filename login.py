import tkinter as tk
from tkinter import messagebox
import sqlite3


# LOGIN FUNCTION
def login():
    username = username_entry.get()
    password = password_entry.get()

    if username == "" or password == "":
        messagebox.showerror("Error", "Please enter all details")
        return

    conn = sqlite3.connect("ecommerce.db")
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM users WHERE username=? AND password=?",
        (username, password)
    )

    user = cursor.fetchone()
    conn.close()

    if user:
        messagebox.showinfo("Success", "Login Successful!")

        # Close login window
        root.destroy()

        # Open Home Page
        import home

    else:
        messagebox.showerror("Error", "Invalid Username or Password")


# REGISTER WINDOW
def register():
    root.destroy()
    import register


# GUI WINDOW
root = tk.Tk()
root.title("E-Commerce Login")
root.geometry("400x350")
root.resizable(False, False)

title = tk.Label(
    root,
    text="E-Commerce Login",
    font=("Arial", 18, "bold")
)
title.pack(pady=20)

tk.Label(root, text="Username", font=("Arial", 12)).pack()

username_entry = tk.Entry(root, font=("Arial", 12), width=25)
username_entry.pack(pady=5)

tk.Label(root, text="Password", font=("Arial", 12)).pack()

password_entry = tk.Entry(
    root,
    show="*",
    font=("Arial", 12),
    width=25
)
password_entry.pack(pady=5)

login_btn = tk.Button(
    root,
    text="Login",
    width=20,
    bg="green",
    fg="white",
    command=login
)
login_btn.pack(pady=15)

register_btn = tk.Button(
    root,
    text="Register",
    width=20,
    bg="blue",
    fg="white",
    command=register
)
register_btn.pack()
root.mainloop()