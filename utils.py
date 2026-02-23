import re

def validate_date(date_str):
    # Regex check for YYYY-MM-DD
    pattern = r"^\d{4}-\d{2}-\d{2}$"
    return re.match(pattern, date_str) is not None

def generate_id(transactions):
    if not transactions:
        return 1
    return max(t["id"] for t in transactions) + 1

def calculate_balance(transactions):
    income = sum(t["amount"] for t in transactions if t["type"] == "income")
    expense = sum(t["amount"] for t in transactions if t["type"] == "expense")
    return income, expense, income - expense