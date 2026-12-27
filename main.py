file = "expenses.txt"

def welcome():
    print("===Personal Expensive Tracker===")
    print("--------------------------------")
    print("1. Add Expenses")
    print("2. view Expenses")
    print("3. Total Expenses")
    print("4. Remove Expenses")
    print("5. Exit")
    print("--------------------------------")
    


def load_expenses():
    expenses = []

    try:
        with open (file,"r") as f:
            for line in f:
                category,amount= line.strip().split(",")
                expenses.append({"category" : category,"amount" : float(amount)})

    except FileNotFoundError:
        print("File doesn't exit.")
    except Exception as e:
        print(e)
    return expenses

def save_expenses(expenses):
    with open(file,"w") as f:
        for e in expenses:
            f.write(f"{e['category']},{e['amount']}\n")


def add_expenses(expenses):
    try:
        category=input("Enter your category:    ")
        amount=float(input("Enter Your amount:  "))
        if amount <= 0:
            print("Amount must be greater than zero.")
            return
        expenses.append({"category": category , "amount": amount})
        save_expenses(expenses)
        print("Expense added Scussesfully")
    except ValueError:
        print("Invalid amount inputed")
    except Exception as e:
        print(e)

def view_expense(expenses):
    if not expenses:
        print("\n There is no expenses to remove")
        return
        
    print("\nExpense:   ")
    i = 1
    for e in expenses:
        print(f"{i}. {e['category']} = {e['amount']}")
        i += 1
    print()

def total_expense(expenses):
    total = 0
    for e in expenses:
        total += e["amount"]
    print(f"Your Total Expenditure is:  {total}$")

def remove_expenses(expenses):
    if not expenses:
        print("\n There is no expenses to display")
        return

    try:
        number = int(input("Enter your number:  "))
        if number >= 1 and number <= len(expenses):
            removed = expenses.pop(number - 1)
            save_expenses(expenses)
            print(f"Removed: {removed['category']} - {removed['amount']}")

        else:
            print("Invalid Number \n")

    except ValueError:
        print("Enter a valid value  \n")

def main():
    
    expenses = load_expenses()
    while True:
        welcome()
        choice = input("Choose: ")
        if choice == "1":
            add_expenses(expenses)
        elif choice == "2":
            view_expense(expenses)
        
        elif choice == "3":
            total_expense(expenses)
        elif choice == "4":
            remove_expenses(expenses)
        elif choice == "5":
            print("Thank You for using out Expense tracker")
            break
        else:
            print("Invalid Input")

main()
