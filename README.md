# Personal Finance Manager (CLI)

## Description
A pure Python Command-Line application to manage personal finances. It allows users to track their income and expenses, view summaries, and permanently store data using JSON.

## Features
- Add Income and Expense transactions.
- View all transactions or filter them by category.
- Calculate and view the total balance.
- Generate a monthly financial summary.
- Delete specific transactions.
- Persistent data storage using a `data.json` file.
- Robust error handling and input validation (Regex for dates).

## Concepts Covered
- Python Data Structures (Lists, Dictionaries)
- File Handling & JSON Storage
- Error Handling (try/except)
- Regular Expressions (Regex)
- Modular Programming

## Folder Structure
finance-manager/
├── main.py
├── storage.py
├── utils.py
├── data.json
└── README.md


## Installation & How to Run
1. Ensure you have Python 3.x installed on your system.
2. Clone this repository to your local machine.
3. Open your terminal and navigate to the project folder.
4. Run the application using the command: `python main.py`