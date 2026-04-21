import customtkinter as ctk
import os

# Files
USER_FILE = "user.txt"
INCOME_FILE = "incomes.txt"
EXPENSE_FILE = "expenses.txt"

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

# ---------------- LOGIC ----------------
def save_user():
    name = user_entry.get()
    if name:
        with open(USER_FILE, "w") as f:
            f.write(name)
        user_label.configure(text=f"User: {name}")

def add_income():
    try:
        amount = float(income_entry.get())
        with open(INCOME_FILE, "a") as f:
            f.write(f"{amount}\n")
        income_entry.delete(0, "end")
    except:
        pass

def add_expense():
    try:
        amount = float(expense_entry.get())
        category = category_option.get()

        with open(EXPENSE_FILE, "a") as f:
            f.write(f"{category},{amount}\n")

        expense_entry.delete(0, "end")
    except:
        pass

def get_total_income():
    total = 0
    if os.path.exists(INCOME_FILE):
        with open(INCOME_FILE, "r") as f:
            for line in f:
                total += float(line.strip())
    return total

def get_expenses():
    expenses = {"Ushqim": 0, "Rekreacion": 0, "Shkollë": 0}

    if os.path.exists(EXPENSE_FILE):
        with open(EXPENSE_FILE, "r") as f:
            for line in f:
                category, amount = line.strip().split(",")
                expenses[category] += float(amount)

    return expenses

def show_report():
    income = get_total_income()
    expenses = get_expenses()
    total_exp = sum(expenses.values())

    report_text = f"""
----- RAPORT -----

Të hyrat: {income} €
Shpenzimet: {total_exp} €

Ushqim: {expenses['Ushqim']} €
Rekreacion: {expenses['Rekreacion']} €
Shkollë: {expenses['Shkollë']} €

Bilanci: {income - total_exp} €
"""
    report_box.delete("1.0", "end")
    report_box.insert("end", report_text)

# ---------------- UI ----------------
app = ctk.CTk()
app.title("Finance Tracker")
app.geometry("500x600")

# USER
user_label = ctk.CTkLabel(app, text="User: Nuk ka", font=("Arial", 16))
user_label.pack(pady=10)

user_entry = ctk.CTkEntry(app, placeholder_text="Shkruaj emrin")
user_entry.pack(pady=5)

user_btn = ctk.CTkButton(app, text="Ruaj User", command=save_user)
user_btn.pack(pady=5)

# INCOME
ctk.CTkLabel(app, text="Shto të hyrat").pack(pady=10)

income_entry = ctk.CTkEntry(app, placeholder_text="Shuma €")
income_entry.pack(pady=5)

income_btn = ctk.CTkButton(app, text="Shto të hyrë", command=add_income)
income_btn.pack(pady=5)

# EXPENSE
ctk.CTkLabel(app, text="Shto shpenzim").pack(pady=10)

expense_entry = ctk.CTkEntry(app, placeholder_text="Shuma €")
expense_entry.pack(pady=5)

category_option = ctk.CTkOptionMenu(app, values=["Ushqim", "Rekreacion", "Shkollë"])
category_option.pack(pady=5)

expense_btn = ctk.CTkButton(app, text="Shto shpenzim", command=add_expense)
expense_btn.pack(pady=5)

# REPORT
report_btn = ctk.CTkButton(app, text="Shfaq raportin", command=show_report)
report_btn.pack(pady=10)

report_box = ctk.CTkTextbox(app, height=200)
report_box.pack(pady=10, padx=10)

app.mainloop()