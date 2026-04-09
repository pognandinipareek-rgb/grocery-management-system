"""
Grocery Management System (Beautiful UI, Registration → Login → Role Dashboards)
- Text-file storage: users.txt, inventory.txt, sales.txt
- No PDF generation
- Customer sees a landing page after login with clear options:
    * View Items
    * Add to Cart
    * Search Items
    * View Cart & Checkout
- Shopkeeper has Inventory management + Sales view
- Human-written style, varied naming and comments for clarity
- Copy-paste into a file (e.g., grocery_beautiful.py) and run with: python grocery_beautiful.py
"""

import os
import tkinter as tk
from tkinter import ttk, messagebox, simpledialog
from datetime import datetime

# -------------------------
# Files & small setup
# -------------------------
USERS_FILE = "users.txt"
INVENTORY_FILE = "inventory.txt"
SALES_FILE = "sales.txt"

for f in (USERS_FILE, INVENTORY_FILE, SALES_FILE):
    if not os.path.exists(f):
        open(f, "a").close()

# -------------------------
# Simple data helpers (text-file based)
# -------------------------
def load_users():
    """Return list of user dicts from users.txt"""
    result = []
    try:
        with open(USERS_FILE, "r") as fh:
            for line in fh:
                parts = line.strip().split(",")
                if len(parts) >= 3:
                    result.append({"username": parts[0], "password": parts[1], "role": parts[2]})
    except Exception:
        pass
    return result

def register_user(username, password, role):
    """Add a user if username not already present"""
    existing = load_users()
    for u in existing:
        if u["username"] == username:
            return False
    with open(USERS_FILE, "a") as fh:
        fh.write(f"{username},{password},{role}\n")
    return True

def load_inventory():
    """Return list of items (dictionaries) from inventory.txt"""
    items = []
    try:
        with open(INVENTORY_FILE, "r") as fh:
            for line in fh:
                parts = line.strip().split(",")
                if len(parts) == 4:
                    try:
                        items.append({
                            "id": parts[0],
                            "name": parts[1],
                            "price": float(parts[2]),
                            "qty": int(parts[3])
                        })
                    except Exception:
                        continue
    except Exception:
        pass
    return items

def save_inventory(items):
    """Write whole inventory list back to file"""
    with open(INVENTORY_FILE, "w") as fh:
        for it in items:
            fh.write(f"{it['id']},{it['name']},{it['price']},{it['qty']}\n")

def append_sale_record(username, item_name, qty, amount):
    ts = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(SALES_FILE, "a") as fh:
        fh.write(f"{ts},{username},{item_name},{qty},{amount}\n")

def read_sales():
    rows = []
    try:
        with open(SALES_FILE, "r") as fh:
            for line in fh:
                parts = line.strip().split(",")
                if len(parts) >= 5:
                    rows.append({
                        "time": parts[0],
                        "user": parts[1],
                        "item": parts[2],
                        "qty": parts[3],
                        "amount": parts[4]
                    })
    except Exception:
        pass
    return rows

# -------------------------
# UI helpers & styles
# -------------------------
BASE_BG = "#f1f8f1"     # soft green background
ACCENT = "#2e7d32"      # deep green for headings
BUTTON_BG = "#ffffff"
BUTTON_FG = ACCENT

def center_window(win, w=700, h=500):
    win.update_idletasks()
    sw = win.winfo_screenwidth()
    sh = win.winfo_screenheight()
    x = (sw - w) // 2
    y = (sh - h) // 2
    win.geometry(f"{w}x{h}+{x}+{y}")

# -------------------------
# Registration window
# -------------------------
def registration_screen():
    root = tk.Tk()
    root.title("Register - Grocery App")
    root.configure(bg=BASE_BG)
    center_window(root, 480, 420)

    tk.Label(root, text="Create Account", font=("Georgia", 20, "bold"),
             bg=BASE_BG, fg=ACCENT).pack(pady=(20, 8))

    frame = tk.Frame(root, bg=BASE_BG)
    frame.pack(pady=10, padx=18, fill="x")

    tk.Label(frame, text="Username", bg=BASE_BG, font=("Arial", 11)).pack(anchor="w")
    username_e = tk.Entry(frame, font=("Arial", 12))
    username_e.pack(fill="x", pady=6)

    tk.Label(frame, text="Password", bg=BASE_BG, font=("Arial", 11)).pack(anchor="w")
    password_e = tk.Entry(frame, show="*", font=("Arial", 12))
    password_e.pack(fill="x", pady=6)

    tk.Label(frame, text="Role", bg=BASE_BG, font=("Arial", 11)).pack(anchor="w")
    role_combo = ttk.Combobox(frame, values=["Shopkeeper", "Customer"], state="readonly", font=("Arial", 11))
    role_combo.pack(fill="x", pady=6)
    role_combo.set("Customer")

    def do_register():
        uname = username_e.get().strip()
        pwd = password_e.get().strip()
        role = role_combo.get().strip()

        if not uname or not pwd or not role:
            messagebox.showwarning("Missing data", "Please fill every field.")
            return

        ok = register_user(uname, pwd, role)
        if not ok:
            messagebox.showerror("Duplicate", "This username already exists. Choose another.")
            return

        messagebox.showinfo("Done", f"Account created for {uname} as {role}. Now login.")
        root.destroy()
        login_screen()

    btn = tk.Button(root, text="Create Account", bg=BUTTON_BG, fg=BUTTON_FG,
                    font=("Verdana", 12, "bold"), command=do_register)
    btn.pack(pady=18)

    tk.Button(root, text="Already have account? Sign in", bg="#eef7ee", fg=ACCENT,
              command=lambda: (root.destroy(), login_screen())).pack(pady=6)

    root.mainloop()

# -------------------------
# Login window
# -------------------------
def login_screen():
    root = tk.Tk()
    root.title("Login - Grocery App")
    root.configure(bg=BASE_BG)
    center_window(root, 460, 380)

    tk.Label(root, text="Welcome Back", font=("Georgia", 20, "bold"),
             bg=BASE_BG, fg=ACCENT).pack(pady=(18, 6))

    vframe = tk.Frame(root, bg=BASE_BG)
    vframe.pack(padx=20, pady=6, fill="x")

    tk.Label(vframe, text="Username", bg=BASE_BG, font=("Arial", 11)).pack(anchor="w")
    user_entry = tk.Entry(vframe, font=("Arial", 12))
    user_entry.pack(fill="x", pady=6)

    tk.Label(vframe, text="Password", bg=BASE_BG, font=("Arial", 11)).pack(anchor="w")
    pass_entry = tk.Entry(vframe, show="*", font=("Arial", 12))
    pass_entry.pack(fill="x", pady=6)

    tk.Label(vframe, text="Role", bg=BASE_BG, font=("Arial", 11)).pack(anchor="w")
    role_sel = ttk.Combobox(vframe, values=["Shopkeeper", "Customer"], state="readonly", font=("Arial", 11))
    role_sel.pack(fill="x", pady=6)
    role_sel.set("Customer")

    def attempt_login():
        uname = user_entry.get().strip()
        pwd = pass_entry.get().strip()
        role = role_sel.get().strip()

        if not uname or not pwd:
            messagebox.showwarning("Incomplete", "Enter both username and password.")
            return

        users = load_users()
        for u in users:
            if u["username"] == uname and u["password"] == pwd and u["role"] == role:
                messagebox.showinfo("Hello", f"Welcome {uname} ({role})")
                root.destroy()
                if role == "Shopkeeper":
                    shopkeeper_panel(uname)
                else:
                    customer_landing(uname)
                return

        messagebox.showerror("Failed", "Invalid credentials or role.")

    tk.Button(root, text="Login", bg=BUTTON_BG, fg=BUTTON_FG,
              font=("Verdana", 12, "bold"), command=attempt_login).pack(pady=12)

    tk.Button(root, text="Create new account", bg="#eef7ee", fg=ACCENT,
              command=lambda: (root.destroy(), registration_screen())).pack(pady=6)

    root.mainloop()

# -------------------------
# Shopkeeper dashboard
# -------------------------
def shopkeeper_panel(username):
    window = tk.Tk()
    window.title(f"Shopkeeper - {username}")
    window.configure(bg="#f7fff7")
    center_window(window, 900, 600)

    header = tk.Label(window, text=f"Shopkeeper Dashboard — {username}", font=("Georgia", 20, "bold"),
                      bg="#f7fff7", fg=ACCENT)
    header.pack(pady=12)

    main = tk.Frame(window, bg="#f7fff7")
    main.pack(fill="both", expand=True, padx=12, pady=8)

    # left: inventory table
    left = tk.Frame(main, bg="#f7fff7")
    left.pack(side="left", fill="both", expand=True, padx=(0,8))

    columns = ("ID", "Name", "Price", "Qty")
    tree = ttk.Treeview(left, columns=columns, show="headings", height=20)
    for c in columns:
        tree.heading(c, text=c)
        tree.column(c, width=140, anchor="w")
    tree.pack(side="left", fill="both", expand=True)

    sb = ttk.Scrollbar(left, orient="vertical", command=tree.yview)
    tree.configure(yscroll=sb.set)
    sb.pack(side="right", fill="y")

    def load_tree():
        tree.delete(*tree.get_children())
        for it in load_inventory():
            tree.insert("", "end", values=(it["id"], it["name"], f"{it['price']:.2f}", it["qty"]))

    load_tree()

    # right: controls
    right = tk.Frame(main, bg="#f7fff7", width=300)
    right.pack(side="right", fill="y")

    tk.Label(right, text="Inventory Actions", font=("Arial", 14, "bold"), bg="#f7fff7").pack(pady=(4,8))

    # form entries
    tk.Label(right, text="ID", bg="#f7fff7").pack(anchor="w", padx=8)
    e_id = tk.Entry(right)
    e_id.pack(fill="x", padx=8, pady=4)

    tk.Label(right, text="Name", bg="#f7fff7").pack(anchor="w", padx=8)
    e_name = tk.Entry(right)
    e_name.pack(fill="x", padx=8, pady=4)

    tk.Label(right, text="Price", bg="#f7fff7").pack(anchor="w", padx=8)
    e_price = tk.Entry(right)
    e_price.pack(fill="x", padx=8, pady=4)

    tk.Label(right, text="Quantity", bg="#f7fff7").pack(anchor="w", padx=8)
    e_qty = tk.Entry(right)
    e_qty.pack(fill="x", padx=8, pady=4)

    def add_or_update():
        iid = e_id.get().strip()
        name = e_name.get().strip()
        try:
            price = float(e_price.get().strip())
            qty = int(e_qty.get().strip())
        except Exception:
            messagebox.showerror("Invalid", "Price must be a number and quantity an integer.")
            return
        if not iid or not name:
            messagebox.showerror("Missing", "Please fill ID and Name.")
            return

        inventory = load_inventory()
        for it in inventory:
            if it["id"] == iid:
                it["name"] = name
                it["price"] = price
                it["qty"] = qty
                save_inventory(inventory)
                load_tree()
                messagebox.showinfo("Updated", f"Item {iid} updated.")
                return

        inventory.append({"id": iid, "name": name, "price": price, "qty": qty})
        save_inventory(inventory)
        load_tree()
        messagebox.showinfo("Added", f"Item {iid} added.")

    def delete_selected():
        sel = tree.selection()
        if not sel:
            messagebox.showwarning("Select", "Pick an item row first.")
            return
        vals = tree.item(sel[0], "values")
        iid = vals[0]
        inventory = load_inventory()
        newlist = [it for it in inventory if it["id"] != iid]
        save_inventory(newlist)
        load_tree()
        messagebox.showinfo("Deleted", f"Item {iid} removed.")

    tk.Button(right, text="Add / Update Item", bg=BUTTON_BG, fg=BUTTON_FG,
              command=add_or_update).pack(fill="x", padx=8, pady=8)
    tk.Button(right, text="Delete Selected", bg="#ffdddd",
              command=delete_selected).pack(fill="x", padx=8, pady=4)

    def on_tree_select(event):
        sel = tree.selection()
        if not sel:
            return
        vals = tree.item(sel[0], "values")
        e_id.delete(0, tk.END); e_id.insert(0, vals[0])
        e_name.delete(0, tk.END); e_name.insert(0, vals[1])
        e_price.delete(0, tk.END); e_price.insert(0, vals[2])
        e_qty.delete(0, tk.END); e_qty.insert(0, vals[3])
    tree.bind("<<TreeviewSelect>>", on_tree_select)

    # sales viewer
    def open_sales_window():
        swin = tk.Toplevel(window)
        swin.title("Sales Records")
        swin.configure(bg="#ffffff")
        center_window(swin, 760, 420)

        st = ttk.Treeview(swin, columns=("Time", "User", "Item", "Qty", "Amount"), show="headings")
        for c in ("Time", "User", "Item", "Qty", "Amount"):
            st.heading(c, text=c)
            st.column(c, width=140, anchor="w")
        st.pack(fill="both", expand=True, padx=8, pady=8)

        for r in read_sales():
            st.insert("", "end", values=(r["time"], r["user"], r["item"], r["qty"], r["amount"]))

    tk.Button(right, text="View Sales", bg="#cfe9ff", command=open_sales_window).pack(fill="x", padx=8, pady=6)

    # bottom logout
    def logout():
        window.destroy()
        login_screen()
    tk.Button(window, text="Logout", bg="#fafafa", command=logout).pack(side="bottom", pady=8)

    window.mainloop()

# -------------------------
# Customer landing & dashboards
# -------------------------
def customer_landing(username):
    """After customer logs in, show a landing page with options"""
    landing = tk.Tk()
    landing.title(f"Customer - {username}")
    landing.configure(bg=BASE_BG)
    center_window(landing, 700, 480)

    tk.Label(landing, text=f"Hello, {username}", font=("Georgia", 20, "bold"),
             bg=BASE_BG, fg=ACCENT).pack(pady=12)

    tk.Label(landing, text="Choose an action", font=("Arial", 12), bg=BASE_BG).pack(pady=6)

    btn_frame = tk.Frame(landing, bg=BASE_BG)
    btn_frame.pack(pady=18, padx=12)

    # open various pages similar to the older code structure

    def open_view_items():
        view_items_window(username)

    def open_search_items():
        search_items_window()

    def open_add_to_cart():
        add_to_cart_window(username)

    def open_view_cart():
        cart_window(username)

    # Buttons arranged in grid
    bstyle = {"font": ("Verdana", 12), "bg": BUTTON_BG, "fg": BUTTON_FG, "width": 20, "height": 2}
    tk.Button(btn_frame, text="View Items", command=open_view_items, **bstyle).grid(row=0, column=0, padx=8, pady=8)
    tk.Button(btn_frame, text="Search Items", command=open_search_items, **bstyle).grid(row=0, column=1, padx=8, pady=8)
    tk.Button(btn_frame, text="Add to Cart", command=open_add_to_cart, **bstyle).grid(row=1, column=0, padx=8, pady=8)
    tk.Button(btn_frame, text="View Cart & Checkout", command=open_view_cart, **bstyle).grid(row=1, column=1, padx=8, pady=8)

    def signout():
        landing.destroy()
        login_screen()
    tk.Button(landing, text="Logout", bg="#f5f5f5", command=signout).pack(side="bottom", pady=8)

    landing.mainloop()

# A global in-memory cart for the simple demo (cleared on checkout)
GLOBAL_CART = []

# -------------------------
# View Items window
# -------------------------
def view_items_window(username=None):
    win = tk.Toplevel()
    win.title("All Items")
    win.configure(bg="#ffffff")
    center_window(win, 720, 520)

    header = tk.Label(win, text="Available Items", font=("Georgia", 16, "bold"), bg="#ffffff", fg=ACCENT)
    header.pack(pady=10)

    cols = ("ID", "Name", "Price", "Qty")
    view = ttk.Treeview(win, columns=cols, show="headings")
    for c in cols:
        view.heading(c, text=c)
        view.column(c, width=150, anchor="w")
    view.pack(fill="both", expand=True, padx=12, pady=8)

    for it in load_inventory():
        view.insert("", "end", values=(it["id"], it["name"], f"{it['price']:.2f}", it["qty"]))

    tk.Button(win, text="Close", command=win.destroy, bg="#f0f0f0").pack(pady=8)

# -------------------------
# Search Items window
# -------------------------
def search_items_window():
    s = tk.Toplevel()
    s.title("Search Items")
    s.configure(bg=BASE_BG)
    center_window(s, 640, 420)

    tk.Label(s, text="Search", font=("Georgia", 16, "bold"), bg=BASE_BG, fg=ACCENT).pack(pady=8)
    frm = tk.Frame(s, bg=BASE_BG)
    frm.pack(pady=6)

    tk.Label(frm, text="Keyword:", bg=BASE_BG).grid(row=0, column=0, padx=6)
    kw = tk.Entry(frm, width=40)
    kw.grid(row=0, column=1, padx=6)

    cols = ("ID", "Name", "Price", "Qty")
    results = ttk.Treeview(s, columns=cols, show="headings")
    for c in cols:
        results.heading(c, text=c)
        results.column(c, width=140, anchor="w")
    results.pack(fill="both", expand=True, padx=12, pady=8)

    def do_search():
        q = kw.get().strip().lower()
        results.delete(*results.get_children())
        for it in load_inventory():
            if q == "" or q in it["name"].lower() or q == it["id"].lower():
                results.insert("", "end", values=(it["id"], it["name"], f"{it['price']:.2f}", it["qty"]))
    tk.Button(frm, text="Search", command=do_search, bg=BUTTON_BG, fg=BUTTON_FG).grid(row=0, column=2, padx=6)

    tk.Button(s, text="Close", command=s.destroy, bg="#f0f0f0").pack(pady=8)

# -------------------------
# Add to Cart window (customer adds items to cart)
# -------------------------
def add_to_cart_window(username):
    win = tk.Toplevel()
    win.title("Add to Cart")
    win.configure(bg="#ffffff")
    center_window(win, 660, 480)

    tk.Label(win, text="Select an item to add to your cart", font=("Arial", 14), bg="#ffffff").pack(pady=8)

    cols = ("ID", "Name", "Price", "Qty")
    tree = ttk.Treeview(win, columns=cols, show="headings", height=15)
    for c in cols:
        tree.heading(c, text=c)
        tree.column(c, width=140, anchor="w")
    tree.pack(fill="both", expand=True, padx=12, pady=6)

    for it in load_inventory():
        tree.insert("", "end", values=(it["id"], it["name"], f"{it['price']:.2f}", it["qty"]))

    def add_selected():
        sel = tree.selection()
        if not sel:
            messagebox.showwarning("Pick", "Select a product from the list.")
            return
        vals = tree.item(sel[0], "values")
        item_id, name, price_s, qty_s = vals
        price = float(price_s)
        stock = int(qty_s)

        qty = simpledialog.askinteger("Quantity", f"How many {name} (Available: {stock})?", minvalue=1, maxvalue=stock)
        if qty is None:
            return
        # append to global cart as (id,name,unit,qty)
        GLOBAL_CART.append((item_id, name, price, qty))
        messagebox.showinfo("Added", f"{name} x{qty} added to cart.")
    tk.Button(win, text="Add Selected to Cart", command=add_selected, bg=BUTTON_BG, fg=BUTTON_FG).pack(pady=8)
    tk.Button(win, text="Close", command=win.destroy, bg="#f0f0f0").pack(pady=6)

# -------------------------
# Cart window and checkout
# -------------------------
def cart_window(username):
    win = tk.Toplevel()
    win.title("Your Cart")
    win.configure(bg="#f9fff9")
    center_window(win, 680, 520)

    tk.Label(win, text=f"{username}'s Cart", font=("Georgia", 16, "bold"), bg="#f9fff9", fg=ACCENT).pack(pady=8)

    cols = ("Name", "Qty", "Unit", "LineTotal")
    cart_view = ttk.Treeview(win, columns=cols, show="headings", height=12)
    for c in cols:
        cart_view.heading(c, text=c)
        cart_view.column(c, width=150, anchor="w")
    cart_view.pack(fill="both", expand=True, padx=12, pady=8)

    def refresh_cart():
        cart_view.delete(*cart_view.get_children())
        for item_id, name, unit, qty in GLOBAL_CART:
            cart_view.insert("", "end", values=(name, qty, f"{unit:.2f}", f"{unit*qty:.2f}"))
        total = sum(unit * qty for (_, _, unit, qty) in GLOBAL_CART)
        total_label.config(text=f"Total: Rs. {total:.2f}")

    total_label = tk.Label(win, text="Total: Rs. 0.00", font=("Arial", 14, "bold"), bg="#f9fff9")
    total_label.pack(pady=6)

    refresh_cart()

    def remove_selected():
        sel = cart_view.selection()
        if not sel:
            messagebox.showwarning("Select", "Pick a cart row to remove.")
            return
        vals = cart_view.item(sel[0], "values")
        name = vals[0]
        # remove first match of name in GLOBAL_CART
        for i, rec in enumerate(GLOBAL_CART):
            if rec[1] == name:
                GLOBAL_CART.pop(i)
                break
        refresh_cart()
        messagebox.showinfo("Removed", f"{name} removed from cart.")

    def finalize_purchase():
        if not GLOBAL_CART:
            messagebox.showwarning("Empty", "Your cart is empty.")
            return

        # Process each cart item: reduce inventory, record sale
        inventory = load_inventory()
        for item_id, name, unit, qty in GLOBAL_CART:
            for it in inventory:
                if it["id"] == item_id:
                    if it["qty"] < qty:
                        messagebox.showerror("Stock", f"Insufficient stock for {name}.")
                        return
                    it["qty"] -= qty
                    append_sale_record(username, name, qty, round(unit * qty, 2))
                    break
        save_inventory(inventory)
        total = sum(unit * qty for (_, _, unit, qty) in GLOBAL_CART)
        GLOBAL_CART.clear()
        refresh_cart()
        messagebox.showinfo("Success", f"Purchase completed. Total paid: Rs. {total:.2f}")

    btn_frame = tk.Frame(win, bg="#f9fff9")
    btn_frame.pack(pady=6)
    tk.Button(btn_frame, text="Remove Selected", command=remove_selected, bg="#ffd6d6").pack(side="left", padx=8)
    tk.Button(btn_frame, text="Checkout", command=finalize_purchase, bg="#cfe9c8").pack(side="left", padx=8)
    tk.Button(win, text="Close", command=win.destroy, bg="#f0f0f0").pack(pady=8)

# -------------------------
# Program entry
# -------------------------
if __name__ == "__main__":
    # Start at registration page (user can choose to go to login from there)
    registration_screen()