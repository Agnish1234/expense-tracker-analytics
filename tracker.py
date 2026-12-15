import sqlite3
from datetime import datetime
import matplotlib.pyplot as plt

DB_NAME = "expenses.db"

def init_db():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS expenses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            date TEXT NOT NULL,
            category TEXT NOT NULL,
            amount REAL NOT NULL,
            description TEXT
        )
    ''')

    cursor.execute('''
    CREATE TABLE IF NOT EXISTS budgets (
        category TEXT PRIMARY KEY,
        monthly_limit REAL NOT NULL
    )
''')

    conn.commit()
    conn.close()

def add_expense(date, category, amount, description):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute('''
        INSERT INTO expenses (date, category, amount, description)
        VALUES (?, ?, ?, ?)
    ''', (date, category, amount, description))
    conn.commit()
    conn.close()

def get_expenses():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    
    cursor.execute('SELECT id, date, category, amount, description FROM expenses ORDER BY date DESC')
    rows = cursor.fetchall()
    conn.close()
    return rows

def update_expense(expense_id, new_amount, new_description):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute('''
        UPDATE expenses
        SET amount = ?, description = ?
        WHERE id = ?
    ''', (new_amount, new_description, expense_id))
    conn.commit()
    updated = cursor.rowcount > 0
    conn.close()
    return updated

def delete_expense(expense_id):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute('DELETE FROM expenses WHERE id = ?', (expense_id,))
    conn.commit()
    deleted = cursor.rowcount > 0  
    conn.close()
    return deleted

def check_budget_alert(category, month_year):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute('SELECT monthly_limit FROM budgets WHERE category = ?', (category,))
    budget_row = cursor.fetchone() 

    if not budget_row:
        conn.close()
        return 

    limit = budget_row[0]

    cursor.execute('''
        SELECT SUM(amount) FROM expenses
        WHERE category = ? AND date LIKE ?
    ''', (category, f'%-{month_year}'))
    
    total_spent = cursor.fetchone()[0] or 0.0 
    conn.close()

    percent_used = (total_spent / limit) * 100

    if total_spent > limit:
        print(f"ALERT: You EXCEEDED your {category} budget for {month_year}! (Spent ₹{total_spent:.2f} / ₹{limit:.2f} - {percent_used:.1f}%)")
    elif percent_used >= 80:
        print(f"WARNING: You have used {percent_used:.1f}% of your {category} budget for {month_year}! (₹{total_spent:.2f} / ₹{limit:.2f})")

def set_budget(category, monthly_limit):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute('''
        INSERT OR REPLACE INTO budgets (category, monthly_limit)
        VALUES (?, ?)
    ''', (category, monthly_limit))
    conn.commit()
    conn.close()

def get_expenses_by_category(category):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    
    cursor.execute('''
        SELECT id, date, category, amount, description 
        FROM expenses 
        WHERE category = ? 
        ORDER BY date DESC
    ''', (category,))
    
    rows = cursor.fetchall()
    conn.close()
    return rows

def get_category_summary():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute('''
        SELECT category, SUM(amount)
        FROM expenses
        GROUP BY category
        ORDER BY SUM(amount) DESC
    ''')
    rows = cursor.fetchall()  
    conn.close()
    return rows

def plot_monthly_trends():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute('''
        SELECT SUBSTR(date, 4, 7) AS month_year, SUM(amount)
        FROM expenses
        GROUP BY month_year
        ORDER BY SUBSTR(date, 7, 4), SUBSTR(date, 4, 2)
    ''')
    data = cursor.fetchall()
    conn.close()

    if not data:
        print("No expense data available to plot.")
        return

    # Unpack tuples into two lists for Matplotlib
    months = [row[0] for row in data]
    totals = [row[1] for row in data]

    # Build the bar chart
    plt.figure(figsize=(8, 5))
    bars = plt.bar(months, totals, color="#2E86AB", width=0.5)

    plt.title("Monthly Expense Trends", fontsize=14, fontweight="bold")
    plt.xlabel("Month (MM-YYYY)", fontsize=11)
    plt.ylabel("Total Spent (₹)", fontsize=11)
    plt.grid(axis="y", linestyle="--", alpha=0.6)

    # Show exact rupee values on top of each bar
    for bar in bars:
        height = bar.get_height()
        plt.text(bar.get_x() + bar.get_width() / 2, height, f"₹{height:.0f}",
                 ha="center", va="bottom", fontweight="bold")

    plt.tight_layout()
    plt.savefig("monthly_trends.png")  # Saves a PNG copy in your folder!
    print("Chart saved as 'monthly_trends.png' and opening preview...")
    plt.show()

def main():
    init_db()
    
    while True:

      print("\n--- Personal Expense Tracker & Analytics ---")
      print("1. Add Expense")
      print("2. View All Expenses")
      print("3. Update Expense")
      print("4. Delete Expense")
      print("5. Set Monthly Category Budget")
      print("6. View Category Summary & Filter")
      print("7. View Monthly Trends Chart")
      print("8. Exit")

      choice = input("Choose an option (1-8): ")
        
      if choice == "1":
            
            raw_date = input("Enter date (DD-MM-YYYY) or press Enter for today: ").strip()
            if raw_date == "":
                date = datetime.now().strftime("%d-%m-%Y")
            else:
                try:
                    datetime.strptime(raw_date, "%d-%m-%Y")
                    date = raw_date
                except ValueError:
                    print("Invalid date format! Use DD-MM-YYYY.")
                    continue

            category = input("Enter category (e.g., Food, Travel, Bills): ").strip().title()
            if not category:
                print("Category cannot be empty.")
                continue

            try:
                amount = float(input("Enter amount: "))
                if amount <= 0:
                    print("Amount must be greater than 0.")
                    continue
            except ValueError:
                print("Invalid amount! Please enter a number.")
                continue

            description = input("Enter description/note: ").strip()
            
            add_expense(date, category, amount, description)
            print("Expense saved successfully!")
            check_budget_alert(category, date[3:])

      elif choice == "2":
            expenses = get_expenses()
            if not expenses:
                print("No expenses recorded yet.")
            else:
                print("\nID | Date       | Category   | Amount   | Description")
                print("-" * 55)
                for row in expenses:
                    print(f"{row[0]:<2} | {row[1]} | {row[2]:<10} | ₹{row[3]:<7.2f} | {row[4]}")

      elif choice == "3":
            try:
                expense_id = int(input("Enter the Expense ID to update: "))
                new_amount = float(input("Enter new amount: "))
                if new_amount <= 0:
                    print("Amount must be greater than 0.")
                    continue
            except ValueError:
                print("Invalid input! ID must be a whole number and amount must be a number.")
                continue

            new_description = input("Enter new description/note: ").strip()
            if update_expense(expense_id, new_amount, new_description):
                print(f"Expense ID {expense_id} updated successfully!")
            else:
                print(f"No expense found with ID {expense_id}.")

      elif choice == "4":
            try:
                expense_id = int(input("Enter the Expense ID to delete: "))
            except ValueError:
                print("Invalid ID! Please enter a whole number.")
                continue

            if delete_expense(expense_id):
                print(f"Expense ID {expense_id} deleted successfully!")
            else:
                print(f"No expense found with ID {expense_id}.")

      elif choice == "5":
            category = input("Enter category to set budget for (e.g., Food, Travel): ").strip().title()
            if not category:
                print("Category cannot be empty.")
                continue
            try:
                limit = float(input(f"Enter monthly budget limit for {category}: "))
                if limit <= 0:
                    print("Budget limit must be greater than 0.")
                    continue
            except ValueError:
                print("Invalid amount! Please enter a number.")
                continue

            set_budget(category, limit)
            print(f"Monthly budget of ₹{limit:.2f} set for {category}!")

      elif choice == "6":
            print("\n--- Category Summary ---")
            summary = get_category_summary()
            if not summary:
                print("No expenses recorded yet.")
            else:
                for cat, total in summary:
                    print(f"• {cat:<12}: ₹{total:.2f}")

                filter_cat = input("\nEnter a category to view its items (or press Enter to go back): ").strip().title()
                if filter_cat:
                    filtered = get_expenses_by_category(filter_cat)
                    if not filtered:
                        print(f"No expenses found under '{filter_cat}'.")
                    else:
                        print("\nID | Date       | Category   | Amount   | Description")
                        print("-" * 55)
                        for row in filtered:
                            print(f"{row[0]:<2} | {row[1]} | {row[2]:<10} | ₹{row[3]:<7.2f} | {row[4]}")

      elif choice == "7":
            plot_monthly_trends()

      elif choice == "8":
            print("OK! Your expenses are saved.")
            break

      else:
            print("Invalid choice. Please enter 1-8.")


if __name__ == "__main__":
    main()
