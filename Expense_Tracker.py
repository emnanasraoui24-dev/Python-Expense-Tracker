expenses = []


def add_expense():
    description = input("Expense description: ").strip()
    if not description:
        print("Description cannot be empty.")
        return

    raw_amount = input("Expense amount: ").strip().replace(",", ".")
    try:
        amount = float(raw_amount)
    except ValueError:
        print("Invalid amount. Please enter a number.")
        return

    expenses.append({
        "description": description,
        "amount": amount,
        "status": "À faire"
    })
    print("Expense added successfully.")


def show_expenses():
    if not expenses:
        print("No expenses recorded.")
        return

    for number, expense in enumerate(expenses, start=1):
        status = expense.get("status", "À faire")
        print(f"{number}. {expense['description']} - {expense['amount']:.2f} [{status}]")


def search_expenses():
    if not expenses:
        print("No expenses recorded.")
        return

    keyword = input("Search keyword: ").strip().lower()
    matches = [
        (idx, exp) for idx, exp in enumerate(expenses, start=1)
        if keyword in exp["description"].lower()
    ]

    if not matches:
        print("No matching items found.")
        return

    for number, expense in matches:
        status = expense.get("status", "À faire")
        print(f"{number}. {expense['description']} - {expense['amount']:.2f} [{status}]")


def edit_expense():
    if not expenses:
        print("No expenses to edit.")
        return

    show_expenses()
    choice = input("Item number to edit: ").strip()
    if not choice.isdigit():
        print("Invalid number.")
        return

    index = int(choice) - 1
    if not (0 <= index < len(expenses)):
        print("Item number does not exist.")
        return

    new_description = input("New description: ").strip()
    if not new_description:
        print("Description cannot be empty.")
        return

    expenses[index]["description"] = new_description
    print("Item updated successfully.")


def mark_completed():
    if not expenses:
        print("No expenses available.")
        return

    show_expenses()
    choice = input("Item number to mark as completed: ").strip()
    if not choice.isdigit():
        print("Invalid number.")
        return

    index = int(choice) - 1
    if not (0 <= index < len(expenses)):
        print("Item number does not exist.")
        return

    expenses[index]["status"] = "Terminée"
    print(f"Marked as Terminée: {expenses[index]['description']}")


def show_average():
    if not expenses:
        print("No expenses recorded.")
        return

    total = sum(item["amount"] for item in expenses)
    average = total / len(expenses)
    print(f"Average expense: {average:.2f}")


def delete_expense():
    if not expenses:
        print("No expenses to delete.")
        return

    for number, expense in enumerate(expenses, start=1):
        print(f"{number}. {expense['description']}")

    choice = input("Expense number to delete: ").strip()
    if not choice.isdigit():
        print("Invalid expense number.")
        return

    index = int(choice) - 1
    if not (0 <= index < len(expenses)):
        print("Invalid expense number.")
        return

    confirm = input(f"Confirm deleting '{expenses[index]['description']}' (y/n): ").strip().lower()
    if confirm in ("y", "yes", "o", "oui"):
        removed = expenses.pop(index)
        print(f"Deleted: {removed['description']}")
    else:
        print("Deletion cancelled.")


def show_total():
    total = sum(item["amount"] for item in expenses)
    print(f"Total expenses: {total:.2f}")


def main():
    while True:
        print("\n1. Add expense")
        print("2. Show expenses")
        print("3. Search expenses")
        print("4. Edit an expense")
        print("5. Delete an expense")
        print("6. Mark as completed")
        print("7. Show total")
        print("8. Exit")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            add_expense()
        elif choice == "2":
            show_expenses()
        elif choice == "3":
            search_expenses()
        elif choice == "4":
            edit_expense()
        elif choice == "5":
            delete_expense()
        elif choice == "6":
            mark_completed()
        elif choice == "7":
            show_total()
        elif choice == "8":
            break
        else:
            print("Invalid choice.")


if __name__ == "_main_":
    main()
