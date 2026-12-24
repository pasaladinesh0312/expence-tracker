# Week 4: Mini Project – Expense Tracker

A beginner-friendly command-line expense tracker built with Python.

## Features
- Add an expense with date, category, and amount.
- View all saved expenses.
- Show total spending by category.
- Save records in `data/expenses.csv` so they remain available next time.
- Generate a monthly summary: total spent, highest-spending category, and average per calendar day.
- Includes 15 sample expenses.

## Requirements
- Python 3.8 or later
- No third-party packages required

## Run
From the project folder:

```bash
python src/expense_tracker.py
```

The program creates `data/expenses.csv` automatically if it does not exist.

## Sample data
The repository includes 15 sample records in `data/expenses.csv`. The sample dates are in June 2026. Choose month `2026-06` in the monthly summary to view them.

## Google Colab
Upload `src/expense_tracker.py` and `data/expenses.csv` to Colab, or upload this whole project as a ZIP and extract it in the notebook. Run the Python file or paste its code into a cell. Capture your own output screenshots and add your Colab notebook link to your report.

## GitHub upload
1. Extract this ZIP.
2. Create a new GitHub repository.
3. Upload the extracted files.
4. Copy the repository URL into your assignment submission.

## Note
The CSV is stored in the project’s `data` folder. Keep that folder alongside `src` when running the program.
