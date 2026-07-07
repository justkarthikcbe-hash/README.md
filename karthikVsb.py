from tkinter import *
from tkinter import messagebox
import random

# ---------------- Window ----------------
root = Tk()
root.title("Smart Waste Management System")
root.geometry("700x550")
root.configure(bg="#d9fdd3")

users = {}

buyers = [
    ("Green Recyclers", "Karur", "₹50/kg"),
    ("Eco Waste Ltd", "Salem", "₹60/kg"),
    ("Recycle Hub", "Erode", "₹55/kg"),
    ("Clean India", "Chennai", "₹65/kg"),
    ("Nature Scrap", "Coimbatore", "₹58/kg"),
]

# ---------------- Functions ----------------
def clear():
    for widget in root.winfo_children():
        widget.destroy()

def home():
    clear()

    Label(root, text="♻ SMART WASTE MANAGEMENT SYSTEM ♻",
          font=("Arial", 20, "bold"),
          bg="#d9fdd3", fg="green").pack(pady=30)

    Label(root, text="Reduce • Reuse • Recycle",
          font=("Arial", 14),
          bg="#d9fdd3").pack()

    Button(root, text="Start",
           font=("Arial", 14),
           bg="green", fg="white",
           command=register).pack(pady=40)

def register():
    clear()

    Label(root, text="User Registration",
          font=("Arial", 18, "bold"),
          bg="#d9fdd3").pack(pady=15)

    username = Entry(root, width=30)
    password = Entry(root, width=30, show="*")

    Label(root, text="Username", bg="#d9fdd3").pack()
    username.pack(pady=5)

    Label(root, text="Password", bg="#d9fdd3").pack()
    password.pack(pady=5)

    def save():
        users[username.get()] = password.get()
        messagebox.showinfo("Success", "Registration Successful")
        login()

    Button(root, text="Register",
           bg="green", fg="white",
           command=save).pack(pady=20)

def login():
    clear()

    Label(root, text="Login",
          font=("Arial", 18, "bold"),
          bg="#d9fdd3").pack(pady=15)

    username = Entry(root, width=30)
    password = Entry(root, width=30, show="*")

    Label(root, text="Username", bg="#d9fdd3").pack()
    username.pack(pady=5)

    Label(root, text="Password", bg="#d9fdd3").pack()
    password.pack(pady=5)

    def check():
        if username.get() in users and users[username.get()] == password.get():
            waste()
        else:
            messagebox.showerror("Error", "Invalid Login")

    Button(root, text="Login",
           bg="blue", fg="white",
           command=check).pack(pady=20)

def waste():
    clear()

    Label(root, text="Waste Details",
          font=("Arial", 18, "bold"),
          bg="#d9fdd3").pack(pady=10)

    waste_name = Entry(root, width=30)
    quantity = Entry(root, width=30)
    location = Entry(root, width=30)

    Label(root, text="Waste Type", bg="#d9fdd3").pack()
    waste_name.pack()

    Label(root, text="Quantity (kg)", bg="#d9fdd3").pack()
    quantity.pack()

    Label(root, text="Location", bg="#d9fdd3").pack()
    location.pack()

    def show_buyers():
        clear()

        Label(root, text="Available Buyers",
              font=("Arial", 18, "bold"),
              bg="#d9fdd3").pack(pady=15)

        selected = random.sample(buyers, 3)

        for b in selected:
            Frame(root, bg="white", bd=2, relief=RIDGE).pack(fill=X, padx=20, pady=5)

            Label(root,
                  text=f"{b[0]} | {b[1]} | Offer: {b[2]}",
                  font=("Arial", 11),
                  bg="#d9fdd3").pack()

        Button(root,
               text="Accept Best Offer",
               bg="green",
               fg="white",
               command=finish).pack(pady=20)

    Button(root,
           text="Find Buyers",
           bg="orange",
           command=show_buyers).pack(pady=20)

def finish():
    clear()

    Label(root,
          text="✔ Buyer Accepted!",
          font=("Arial", 20, "bold"),
          bg="#d9fdd3",
          fg="green").pack(pady=30)

    Label(root,
          text="Pickup Notification Sent Successfully",
          font=("Arial", 14),
          bg="#d9fdd3").pack(pady=10)

    Label(root,
          text="♻ Thank You For Recycling ♻",
          font=("Arial", 18, "bold"),
          bg="#d9fdd3",
          fg="blue").pack(pady=30)

    Button(root,
           text="Exit",
           bg="red",
           fg="white",
           command=root.destroy).pack()

home()

root.mainloop()
