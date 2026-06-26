import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3

#  DATABASE
conn = sqlite3.connect("ecommerce.db")
cursor = conn.cursor()

#  REMOVE ITEM
def remove_item():
    selected = tree.focus()

    if selected == "":
        messagebox.showwarning("Warning", "Select an item first!")
        return

    values = tree.item(selected, "values")
    cart_id = values[0]

    cursor.execute("DELETE FROM cart WHERE id=?", (cart_id,))
    conn.commit()

    tree.delete(selected)

    total_price()

    messagebox.showinfo("Success", "Item Removed Successfully")


# ---------------- TOTAL ----------------
def total_price():

    cursor.execute("SELECT SUM(price) FROM cart")

    total = cursor.fetchone()[0]

    if total is None:
        total = 0

    total_label.config(text="Total = ₹ {}".format(total))


# ---------------- PLACE ORDER ----------------
def place_order():

    cursor.execute("SELECT SUM(price) FROM cart")

    total = cursor.fetchone()[0]

    if total is None:
        messagebox.showwarning("Warning", "Cart is Empty!")
        return

    username = "customer"

    cursor.execute(
        "INSERT INTO orders(username,total) VALUES(?,?)",
        (username, total)
    )

    cursor.execute("DELETE FROM cart")

    conn.commit()

    messagebox.showinfo(
        "Success",
        "Order Placed Successfully!"
    )

    tree.delete(*tree.get_children())

    total_label.config(text="Total = ₹ 0")


#  BACK
def back():

    conn.close()

    root.destroy()

    import home


# GUI
root = tk.Tk()

root.title("Shopping Cart")

root.geometry("700x450")

# Heading
tk.Label(
    root,
    text="Shopping Cart",
    font=("Arial", 18, "bold")
).pack(pady=10)

# Table
columns = ("ID", "Product", "Price")

tree = ttk.Treeview(root, columns=columns, show="headings")

tree.heading("ID", text="ID")
tree.heading("Product", text="Product")
tree.heading("Price", text="Price")

tree.column("ID", width=50)
tree.column("Product", width=300)
tree.column("Price", width=120)

tree.pack(pady=10)

# Load Cart Items
cursor.execute("SELECT * FROM cart")

rows = cursor.fetchall()

for row in rows:
    tree.insert("", tk.END, values=row)

# Total Label
total_label = tk.Label(
    root,
    text="",
    font=("Arial", 14, "bold")
)

total_label.pack(pady=10)

total_price()

# Buttons
button_frame = tk.Frame(root)

button_frame.pack(pady=10)

tk.Button(
    button_frame,
    text="Remove Item",
    bg="red",
    fg="white",
    width=15,
    command=remove_item
).grid(row=0, column=0, padx=10)

tk.Button(
    button_frame,
    text="Place Order",
    bg="green",
    fg="white",
    width=15,
    command=place_order
).grid(row=0, column=1, padx=10)

tk.Button(
    button_frame,
    text="Back",
    bg="blue",
    fg="white",
    width=15,
    command=back
).grid(row=0, column=2, padx=10)

root.mainloop()