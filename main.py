from storage import load_data, save_data
from utils import validate_date, generate_id, calculate_balance


def main():
    transactions = load_data()

    while True:
        print("\n" + "=" * 6 + " PERSONAL FINANCE MANAGER " + "=" * 6)
        print("1. Add Income")
        print("2. Add Expense")
        print("3. View All Transactions")
        print("4. View Balance")
        print("5. Filter by Category")
        print("6. Monthly Summary")
        print("7. Delete Transaction")
        print("8. Exit")

        choice = input("\nSelect an option: ")

        # 1. ADD INCOME / 2. ADD EXPENSE
        if choice == "1" or choice == "2":
            t_type = "income" if choice == "1" else "expense"

            while True:
                try:
                    amount = float(input("Enter Amount: "))
                    break
                except ValueError:
                    print("❌ Error: Please enter a valid numeric value.")

            category = input("Enter Category: ").strip()

            while True:
                date = input("Enter Date (YYYY-MM-DD): ")
                if validate_date(date):
                    break
                print("❌ Invalid Date Format! Please try again (e.g., 2026-02-23).")

            desc = input("Description: ").strip()

            new_id = generate_id(transactions)

            new_t = {
                "id": new_id,
                "type": t_type,
                "amount": amount,
                "category": category,
                "date": date,
                "description": desc,
            }
            transactions.append(new_t)
            save_data(transactions)

            print(
                f"\n✅ SUCCESS: {t_type.capitalize()} added! (Transaction ID: {new_id})"
            )

        # 3. VIEW ALL TRANSACTIONS
        elif choice == "3":
            if not transactions:
                print("\n❌ No transactions found.")
            else:
                print("\n--- All Transactions ---")
                for t in transactions:
                    print(
                        f"ID: {t['id']} | Type: {t['type'].capitalize()} | Amount: {t['amount']} | Category: {t['category']} | Date: {t['date']} | Desc: {t['description']}"
                    )

        # 4. VIEW BALANCE
        elif choice == "4":
            inc, exp, bal = calculate_balance(transactions)
            print("\n--- Current Balance ---")
            print(f"Total Income:  {inc}")
            print(f"Total Expense: {exp}")
            print(f"Net Balance:   {bal}")

        # 5. FILTER BY CATEGORY
        elif choice == "5":
            cat = input("Enter category to filter by: ").strip().lower()
            filtered_transactions = [
                t for t in transactions if t["category"].strip().lower() == cat
            ]

            if not filtered_transactions:
                print(f"\n❌ No transactions found for category: '{cat}'.")
            else:
                print(f"\n--- Transactions for '{cat}' ---")
                for t in filtered_transactions:
                    print(
                        f"ID: {t['id']} | Type: {t['type'].capitalize()} | Amount: {t['amount']} | Date: {t['date']}"
                    )

        # 6. MONTHLY SUMMARY
        elif choice == "6":
            month_query = input("Enter month (YYYY-MM): ").strip()
            total_income = sum(
                t["amount"]
                for t in transactions
                if t["date"][0:7] == month_query and t["type"] == "income"
            )
            total_expense = sum(
                t["amount"]
                for t in transactions
                if t["date"][0:7] == month_query and t["type"] == "expense"
            )

            print(f"\n--- Summary for {month_query} ---")
            print(f"Total Income:  {total_income}")
            print(f"Total Expense: {total_expense}")
            print(f"Net Balance:   {total_income - total_expense}")

        # 7. DELETE TRANSACTION
        elif choice == "7":
            try:
                del_id = int(input("Enter Transaction ID to delete: "))
                found = False

                for t in transactions:
                    if t["id"] == del_id:
                        transactions.remove(t)
                        found = True
                        break

                if found:
                    save_data(transactions)
                    print(f"\n✅ Transaction ID {del_id} successfully deleted!")
                else:
                    print("\n❌ Error: Transaction ID not found.")
            except ValueError:
                print("\n❌ Error: Please enter a valid numeric ID.")

        # 8. EXIT
        elif choice == "8":
            print("\nGoodbye! Project completely done!\n")
            break

        else:
            print("\n❌ Invalid selection. Please enter a number between 1 and 8.")

        input("\nPress Enter to return to Main Menu...")


if __name__ == "__main__":
    main()
