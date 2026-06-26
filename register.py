import tkinter as tk
from tkinter import messagebox
import sqlite3


#  REGISTER FUNCTION
def register():

    name = name_entry.get()
    username = username_entry.get()
    password = password_entry.get()

    # Check if any field is empty
    if name == "" or username == "" or password == "":
        messagebox.showerror("Error", "Please fill all fields!")
        return

    conn = sqlite3.connect("ecommerce.db")
    cursor = conn.cursor()

    # Check if username already exists
    cursor.execute("SELECT * FROM users WHERE username=?", (username,))
    user = cursor.fetchone()

    if user:
        messagebox.showerror("Error", "Username already exists!")
    else:
        cursor.execute(
            "INSERT INTO users(name, username, password) VALUES (?, ?, ?)",
            (name, username, password)
        )
        conn.commit()

        messagebox.showinfo("Success", "Registration Successful!")

        conn.close()

        root.destroy()

        import login

        return

    conn.close()


# BACK TO LOGIN
def back():

    root.destroy()

    import login


# GUI WINDOW
root = tk.Tk()
root.title("User Registration")
root.geometry("400x450")
root.resizable(False, False)

title = tk.Label(
    root,
    text="Create Account",
    font=("Arial", 18, "bold")
)
title.pack(pady=20)

# Name
tk.Label(root, text="Full Name", font=("Arial", 12)).pack()

name_entry = tk.Entry(root, width=30, font=("Arial", 12))
name_entry.pack(pady=5)

# Username
tk.Label(root, text="Username", font=("Arial", 12)).pack()

username_entry = tk.Entry(root, width=30, font=("Arial", 12))
username_entry.pack(pady=5)

# Password
tk.Label(root, text="Password", font=("Arial", 12)).pack()

password_entry = tk.Entry(
    root,
    show="*",
    width=30,
    font=("Arial", 12)
)
password_entry.pack(pady=5)

# Register Button
register_btn = tk.Button(
    root,
    text="Register",
    width=20,
    bg="green",
    fg="white",
    font=("Arial", 11),
    command=register
)
register_btn.pack(pady=15)

# Back Button
back_btn = tk.Button(
    root,
    text="Back to Login",
    width=20,
    bg="blue",
    fg="white",
    font=("Arial", 11),
    command=back
)
back_btn.pack()

root.mainloop()