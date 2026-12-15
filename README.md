<<<<<<< HEAD
# Personal Expense Tracker & Monthly Analytics

A command-line personal finance and expense tracking application built with **Python**, **SQLite (`sqlite3`)**, and **Matplotlib**.

## Features
- **Full CRUD Operations:** Add, view, update, and delete daily expenses stored persistently in SQLite.
- **Data Integrity & Validation:** Enforces `DD-MM-YYYY` date validation (`datetime`) and parameterized `?` SQL queries.
- **Monthly Budget Alerts:** Set category-wise monthly limits with automatic 80% warning and 100% exceeded alerts.
- **Category Summaries & Visual Charts:** View spending breakdowns by category and generate monthly trend bar charts (`monthly_trends.png`).

## How to Run
   **python tracker.py**

### Step 2: Create a New Empty Repository on GitHub
1. Log into **GitHub** and click the **`+`** icon (top right) -> **New repository**.
2. Name it **`expense-tracker-analytics`** (keep it **Public**).
3. Leave **"Add a README file"** and **".gitignore"** **unchecked** (since you just created them locally).
4. Click **Create repository** and copy the HTTPS URL shown on screen (e.g., `https://github.com/YOUR_USERNAME/expense-tracker-analytics.git`).

---

### Step 3: Push from Your VS Code Terminal
Open your terminal inside `E:\Python Development\expense_tracker` and run these commands one by one:

```powershell
git init
git add .
git commit -m "Initial commit: SQLite expense tracker with budget alerts and Matplotlib analytics"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/expense-tracker-analytics.git
git push -u origin main 
=======
# expense-tracker-analytics
>>>>>>> 00214b23aada8a6c7d3f71f7f42493c1f2ed9013
