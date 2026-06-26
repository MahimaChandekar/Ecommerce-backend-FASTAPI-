import tkinter as tk
from tkinter import messagebox
import sqlite3

#  ADD TO CART
def add_to_cart(product_name, price):
    conn = sqlite3.connect("ecommerce.db")
    cursor = conn.cursor()

    # For now, we use a default username.
    # Later we'll replace this with the logged-in user.
    username = "customer"

    cursor.execute(
        "INSERT INTO cart(username, product_name, price) VALUES (?, ?, ?)",
        (username, product_name, price)
    )

    conn.commit()
    conn.close()

    messagebox.showinfo("Cart", f"{product_name} added to cart!")


# VIEW CART
def open_cart():
    root.destroy()
    import cart

#  LOGOUT
def logout():
    root.destroy()
    import login


#  GUI
root = tk.Tk()
root.title("E-Commerce Store")
root.geometry("650x450")
root.resizable(False, False)

title = tk.Label(
    root,
    text="Welcome to E-Commerce Store",
    font=("Arial", 18, "bold")
)
title.pack(pady=10)

# Product Heading
heading = tk.Frame(root)
heading.pack(fill="x", padx=20)

tk.Label(heading, text="Product", width=20, font=("Arial", 12, "bold")).grid(row=0, column=0)
tk.Label(heading, text="Price", width=10, font=("Arial", 12, "bold")).grid(row=0, column=1)

# Product List
product_frame = tk.Frame(root)
product_frame.pack(pady=10)

conn = sqlite3.connect("ecommerce.db")
cursor = conn.cursor()

cursor.execute("SELECT product_name, price FROM products")
products = cursor.fetchall()

conn.close()

for i, product in enumerate(products):
    name, price = product

    tk.Label(product_frame, text=name, width=20, anchor="w").grid(row=i, column=0, padx=10, pady=5)
    tk.Label(product_frame, text=f"₹ {price}", width=10).grid(row=i, column=1)

    tk.Button(
        product_frame,
        text="Add to Cart",
        bg="green",
        fg="white",
        command=lambda n=name, p=price: add_to_cart(n, p)
    ).grid(row=i, column=2, padx=10)

# Buttons
button_frame = tk.Frame(root)
button_frame.pack(pady=20)

tk.Button(
    button_frame,
    text="View Cart",
    bg="blue",
    fg="white",
    width=15,
    command=open_cart
).grid(row=0, column=0, padx=10)

tk.Button(
    button_frame,
    text="Logout",
    bg="red",
    fg="white",
    width=15,
    command=logout
).grid(row=0, column=1, padx=10)

root.mainloop()