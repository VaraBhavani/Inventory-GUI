# Program for inventory GUI to save and show items

import tkinter as tk 
from tkinter import ttk, messagebox 

inventory = []

def save_item():
    item_id = entry_id.get() 
    item_name = entry_name.get()
    item_price = entry_price.get()
    item_quantity = entry_quantity.get()

    if item_id == "" or item_name == "" or item_price == "" or item_quantity == "":
        messagebox.showerror("Error!", "All fields are required.")
        return

    item = { "id" : item_id, "name" : item_name, "price" : item_price, "quantity" : item_quantity
    }

    inventory.append(item)
    messagebox.showinfo("Success!", "Item saved successfully.")

    entry_id.delete(0, tk.END)
    entry_name.delete(0, tk.END)
    entry_price.delete(0, tk.END)
    entry_quantity.delete(0, tk.END)

def show_items():
    for row in tree.get_children():
        tree.delete(row)
    for item in inventory:
        tree.insert("", tk.END, values = (item["id"], item["name"], item["quantity"], item["price"]))

inventory_window = tk.Tk()
inventory_window.title("Inventory Management System")
inventory_window.geometry("600x500")

item_id_label = tk.Label(inventory_window, text = "Enter Item Id: ")
item_id_label.grid(row = 0, column = 0, padx = 10, pady = 10)
entry_id = tk.Entry(inventory_window)
entry_id.grid(row = 0, column = 1)

item_name_label = tk.Label(inventory_window, text = "Enter Item Name: ")
item_name_label.grid(row = 1, column = 0, padx = 10, pady = 5)
entry_name = tk.Entry(inventory_window)
entry_name.grid(row = 1, column = 1)

item_price_label = tk.Label(inventory_window, text = "Enter Unit Price of Item: ")
item_price_label.grid(row = 2, column = 0, padx = 10, pady = 10)
entry_price = tk.Entry(inventory_window)
entry_price.grid(row = 2, column = 1)

item_quantity_label = tk.Label(inventory_window, text = "Enter Stock Quantity: ")
item_quantity_label.grid(row = 3, column = 0, padx = 10, pady = 10)
entry_quantity = tk.Entry(inventory_window)
entry_quantity.grid(row = 3, column = 1)

save_button = tk.Button(inventory_window, text = "Save Item", command = save_item)
save_button.grid(row = 4, column = 0, columnspan = 2, pady = 10)

show_button = tk.Button(inventory_window, text = "Show Inventory", command = show_items)
show_button.grid(row = 4, column = 1, columnspan = 2, pady = 10)

table_columns = ("id", "name", "qty", "price")

tree = ttk.Treeview(inventory_window, columns = table_columns, show = "headings")

tree.heading("id", text="Item ID")
tree.heading("name", text="Item Name")
tree.heading("price", text="Unit Price")
tree.heading("qty", text="Stock Quantity")

tree.column("id", width=100)
tree.column("name", width=200)
tree.column("qty", width=100)
tree.column("price", width=100)

tree.grid(row=6, column=0, columnspan=2, padx=10, pady=10)

inventory_window.mainloop()