import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3

# Database Connection
conn = sqlite3.connect("ecommerce.db")
cursor = conn.cursor()


#  LOAD PRODUCTS
def load_products():
    tree.delete(*tree.get_children())

    cursor.execute("SELECT * FROM products")
    rows = cursor.fetchall()

    for row in rows:
        tree.insert("", tk.END, values=row)


#  ADD PRODUCT
def add_product():

    name = product_entry.get()
    price = price_entry.get()

    if name == "" or price == "":
        messagebox.showerror("Error", "Enter Product Name and Price")
        return

    cursor.execute(
        "INSERT INTO products(product_name, price) VALUES (?, ?)",
        (name, int(price))
    )

    conn.commit()

    messagebox.showinfo("Success", "Product Added Successfully")

    product_entry.delete(0, tk.END)
    price_entry.delete(0, tk.END)

    load_products()


#  DELETE PRODUCT
def delete_product():

    selected = tree.focus()

    if selected == "":
        messagebox.showwarning("Warning", "Select a Product")
        return

    values = tree.item(selected, "values")
    product_id = values[0]

    cursor.execute(
        "DELETE FROM products WHERE id=?",
        (product_id,)
    )

    conn.commit()

    load_products()

    messagebox.showinfo("Success", "Product Deleted")


#  CLOSE
def close():

    conn.close()
    root.destroy()


# GUI
root = tk.Tk()
root.title("Admin Panel")
root.geometry("700x500")

title = tk.Label(
    root,
    text="Admin Panel",
    font=("Arial", 18, "bold")
)
title.pack(pady=10)

# Product Name
tk.Label(root, text="Product Name").pack()

product_entry = tk.Entry(root, width=30)
product_entry.pack()

# Price
tk.Label(root, text="Price").pack()

price_entry = tk.Entry(root, width=30)
price_entry.pack(pady=5)

# Buttons
button_frame = tk.Frame(root)
button_frame.pack(pady=10)

tk.Button(
    button_frame,
    text="Add Product",
    bg="green",
    fg="white",
    command=add_product
).grid(row=0, column=0, padx=10)

tk.Button(
    button_frame,
    text="Delete Product",
    bg="red",
    fg="white",
    command=delete_product
).grid(row=0, column=1, padx=10)

# Product Table
columns = ("ID", "Product", "Price")

tree = ttk.Treeview(root, columns=columns, show="headings")

tree.heading("ID", text="ID")
tree.heading("Product", text="Product")
tree.heading("Price", text="Price")

tree.column("ID", width=50)
tree.column("Product", width=300)
tree.column("Price", width=100)

tree.pack(pady=20)

load_products()

tk.Button(
    root,
    text="Close",
    bg="blue",
    fg="white",
    command=close
).pack()

root.mainloop()