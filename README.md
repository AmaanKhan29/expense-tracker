# Expense Tracker (Python)

A command-line application to record daily expenses, organise them by category and see where your money goes. Data is saved in a CSV file, so it can also be opened in Excel.

## Features

- Add expenses with date, category, description and amount
- Input validation for dates (`YYYY-MM-DD`) and amounts (positive numbers only)
- View all expenses in a sorted table with a running total
- Filter by category or by month
- Search expenses by keyword in the description
- Spending summary: total per category, percentage share, text bar chart, average and highest expense
- Total spent shown on the main menu, with an option for the all-time and this-month totals
- Delete an expense with confirmation
- Persistent storage in `expenses.csv`; corrupted rows are skipped instead of crashing the app
- Unit tests for the core logic

## Tech Stack

- Python 3.8+ (standard library only, no installation needed)
- Modules: `csv`, `os`, `datetime`, `unittest`

## How to Run

```bash
git clone https://github.com/<your-username>/expense-tracker.git
cd expense-tracker
python expense_tracker.py
```

To try it with ready-made data, copy the sample file first:

```bash
# Windows
copy sample_expenses.csv expenses.csv
# macOS / Linux
cp sample_expenses.csv expenses.csv
```

## Run the Tests

```bash
python -m unittest -v
```

## Sample Output

```
=== Spending Summary ===
Shopping       Rs.    899.00   30.7%  #########################
Education      Rs.    550.00   18.8%  ###############
Food           Rs.    480.00   16.4%  #############
Travel         Rs.    450.50   15.4%  ############
Bills          Rs.    299.00   10.2%  ########
Entertainment  Rs.    250.00    8.5%  ######
------------------------------------------------------------
Total          Rs.   2928.50
```

## Project Structure

```
expense-tracker/
├── expense_tracker.py       # main application
├── test_expense_tracker.py  # unit tests
├── sample_expenses.csv      # demo data
├── .gitignore
└── README.md
```

## Concepts Demonstrated

- Lists and dictionaries to model records
- Functions with a clear separation between logic (pure functions) and input/output
- File handling with the `csv` module
- Input validation and exception handling
- Sorting, filtering and aggregation using built-in functions and lambdas
- Unit testing with `unittest`

## Future Improvements

- Monthly budget with an alert when exceeded
- Edit an existing expense
- Charts with `matplotlib`
- Flask web interface with SQLite or MySQL storage

## Author

Amaan Khan, B.Sc. Computer Science, Royal College, Mira Road
