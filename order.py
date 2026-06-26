import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3

# DATABASE
conn = sqlite3.connect("ecommerce.db")
cursor = conn.cursor()

#  LOAD ORDERS
def load_orders():
    # Clear existing data
    for item in tree.get_children():
        tree.delete(item)

    # Fetch all orders
    cursor.execute("SELECT * FROM orders")
    rows = cursor.fetchall()

    for row in rows:
        tree.insert("", tk.END, values=row)


#  DELETE ORDER
def delete_order():
    selected = tree.focus()

    if selected == "":
        messagebox.showwarning("Warning", "Please select an order.")
        return

    values = tree.item(selected, "values")
    order_id = values[0]

    cursor.execute("DELETE FROM orders WHERE id=?", (order_id,))
    conn.commit()

    load_orders()

    messagebox.showinfo("Success", "Order deleted successfully.")


# REFRESH
def refresh():
    load_orders()


#  CLOSE
def close():
    conn.close()
    root.destroy()


#  GUI
root = tk.Tk()
root.title("Order History")
root.geometry("700x450")
root.resizable(False, False)

title = tk.Label(
    root,
    text="Order History",
    font=("Arial", 18, "bold")
)
title.pack(pady=10)

# Table
columns = ("ID", "Username", "Total")

tree = ttk.Treeview(root, columns=columns, show="headings")

tree.heading("ID", text="Order ID")
tree.heading("Username", text="Username")
tree.heading("Total", text="Total Amount")

tree.column("ID", width=80)
tree.column("Username", width=250)
tree.column("Total", width=150)

tree.pack(pady=20)

load_orders()

# Buttons
button_frame = tk.Frame(root)
button_frame.pack(pady=10)

refresh_btn = tk.Button(
    button_frame,
    text="Refresh",
    width=15,
    bg="green",
    fg="white",
    command=refresh
)
refresh_btn.grid(row=0, column=0, padx=10)

delete_btn = tk.Button(
    button_frame,
    text="Delete Order",
    width=15,
    bg="red",
    fg="white",
    command=delete_order
)
delete_btn.grid(row=0, column=1, padx=10)

close_btn = tk.Button(
    button_frame,
    text="Close",
    width=15,
    bg="blue",
    fg="white",
    command=close
)
close_btn.grid(row=0, column=2, padx=10)

root.mainloop()