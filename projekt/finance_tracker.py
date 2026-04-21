import os

USER_FILE = "user.txt"
INCOME_FILE = "incomes.txt"
EXPENSE_FILE = "expenses.txt"

# ---------------- USER ----------------
def create_user():
    if not os.path.exists(USER_FILE):
        name = input("Shkruaj emrin e userit: ")
        with open(USER_FILE, "w") as f:
            f.write(name)
        print("User u krijua me sukses!\n")
    else:
        with open(USER_FILE, "r") as f:
            name = f.read()
        print(f"Mirë se u ktheve, {name}!\n")

# ---------------- INCOMES ----------------
def add_income():
    amount = float(input("Shkruaj shumën e të hyrave: "))
    with open(INCOME_FILE, "a") as f:
        f.write(f"{amount}\n")
    print("E hyrë u shtua!\n")

def get_total_income():
    total = 0
    if os.path.exists(INCOME_FILE):
        with open(INCOME_FILE, "r") as f:
            for line in f:
                total += float(line.strip())
    return total

# ---------------- EXPENSES ----------------
def add_expense():
    print("Zgjedh kategorinë:")
    print("1. Ushqim")
    print("2. Rekreacion")
    print("3. Shkollë")

    choice = input("Zgjedh (1/2/3): ")

    categories = {
        "1": "Ushqim",
        "2": "Rekreacion",
        "3": "Shkollë"
    }

    if choice not in categories:
        print("Zgjedhje e pavlefshme!\n")
        return

    amount = float(input("Shkruaj shumën e shpenzimit: "))
    category = categories[choice]

    with open(EXPENSE_FILE, "a") as f:
        f.write(f"{category},{amount}\n")

    print("Shpenzimi u regjistrua!\n")

def get_expenses():
    expenses = {
        "Ushqim": 0,
        "Rekreacion": 0,
        "Shkollë": 0
    }

    if os.path.exists(EXPENSE_FILE):
        with open(EXPENSE_FILE, "r") as f:
            for line in f:
                category, amount = line.strip().split(",")
                expenses[category] += float(amount)

    return expenses

# ---------------- REPORT ----------------
def show_report():
    total_income = get_total_income()
    expenses = get_expenses()
    total_expenses = sum(expenses.values())

    print("\n----- RAPORT FINANCIAR -----")
    print(f"Të hyrat totale: {total_income} €")
    print(f"Shpenzimet totale: {total_expenses} €\n")

    print("Shpenzimet sipas kategorisë:")
    for cat, val in expenses.items():
        print(f"{cat}: {val} €")

    print(f"\nBilanci: {total_income - total_expenses} €")
    print("----------------------------\n")

# ---------------- MENU ----------------
def main():
    create_user()

    while True:
        print("1. Shto të hyrat")
        print("2. Shto shpenzim")
        print("3. Shiko raportin")
        print("4. Dil")

        choice = input("Zgjedh opsionin: ")

        if choice == "1":
            add_income()
        elif choice == "2":
            add_expense()
        elif choice == "3":
            show_report()
        elif choice == "4":
            print("Mirupafshim!")
            break
        else:
            print("Opsion i pavlefshëm!\n")

# Run program
main()