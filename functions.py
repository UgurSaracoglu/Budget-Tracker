# ===== BUSINESS LOGIC FUNCTIONS =====
# This file contains all the core functions for the Budget Tracker application

from config import CURRENCY
from storage import save_transactions, load_transactions, delete_data_file

# Global list to store all transactions
# Load transactions from file when module is imported
transactions = load_transactions()


def format_money(amount):
    """
    Format money with proper thousand separators.
    Example: 1234 -> 1.234
    
    Args:
        amount (float): The amount to format
        
    Returns:
        str: Formatted money string
    """
    return f"{amount:,.0f}".replace(",", ".")


def add_transaction(name, amount, transaction_type):
    """
    Add a new transaction to the list and save to file.
    
    Args:
        name (str): Description of the transaction
        amount (float): Amount of money
        transaction_type (str): Either "income" or "expense"
    """
    transactions.append({
        "name": name,
        "amount": amount,
        "type": transaction_type
    })
    # Save to file immediately
    save_transactions(transactions)


def get_total_income():
    """
    Calculate total income from all transactions.
    
    Returns:
        float: Sum of all income transactions
    """
    total = 0
    for transaction in transactions:
        if transaction["type"] == "income":
            total += transaction["amount"]
    return total


def get_total_expense():
    """
    Calculate total expenses from all transactions.
    
    Returns:
        float: Sum of all expense transactions
    """
    total = 0
    for transaction in transactions:
        if transaction["type"] == "expense":
            total += abs(transaction["amount"])
    return total


def get_balance():
    """
    Calculate the balance (income - expense).
    
    Returns:
        float: Current balance
    """
    return get_total_income() - get_total_expense()


def clear_all_transactions():
    """
    Remove all transactions from the list and delete the data file.
    """
    global transactions
    transactions = []
    # Delete the data file
    delete_data_file()


def get_all_transactions():
    """
    Get all transactions with their index.
    
    Returns:
        list: List of tuples (index, transaction)
    """
    return list(enumerate(transactions, 1))
