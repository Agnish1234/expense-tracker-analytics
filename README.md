# **Personal Expense Tracker & Monthly Analytics**

A simple, easy-to-use command-line tool that helps you record daily spending, stick to monthly budgets, and see where your money goes through clear visual charts.

# **Why I Built This**

Keeping track of daily expenses in your head or on paper is hard, and plain spreadsheets get messy fast. This program gives you a clean, menu-driven way to log every rupee you spend, warns you before you overspend in any category, and turns your numbers into an easy-to-read monthly bar chart.

# **What One Can Do With It**

• **Save Expenses Permanently:** Add, view, edit, or delete your daily expenses. Everything is safely saved on your computer in a local database (expenses.db), so your records never disappear when you close the window.

• **Catch Mistakes Automatically:** If you accidentally type letters instead of a price, enter a negative amount, or type a fake calendar date, the app politely warns you instead of crashing.

• **Get Budget Warnings:** Set a monthly spending limit for categories like Food or Travel. The app automatically alerts you when you hit 80% of your limit and warns you if you cross 100%.
• **See Category Totals:** Instantly view how much money you spent in each category or filter the list to inspect one category at a time.

• **Generate Monthly Trend Charts:** With one click, turn your spending history into a clean bar chart saved directly to your folder as monthly_trends.png.

# **How to Run It on Your Computer**


**1. What You Need**

• Python 3 installed on your system.
• Matplotlib (used to draw the monthly bar chart).

**2. Step-by-Step Setup**

Open your terminal or command prompt inside the project folder and run these two commands:
bash
pip install matplotlib
python tracker.py
Use code with caution.

**3. Follow the On-Screen Menu**

Once the program starts, just type a number from 1 to 8 and press Enter to add an expense, set a budget, or view your monthly chart.

Project Files

• tracker.py — The main Python program containing all menus, database rules, and chart logic.
• expenses.db — Created automatically the first time you run the app to store your personal records safely on your machine.
• monthly_trends.png — Generated whenever you view your monthly spending chart.
