# ===== DATA STORAGE FUNCTIONS =====
# This file handles saving and loading data from JSON file

import json
import os

# File name for storing transactions
DATA_FILE = "transactions.json"


def save_transactions(transactions):
    """
    Save all transactions to a JSON file.
    
    Args:
        transactions (list): List of all transactions to save
    """
    try:
        with open(DATA_FILE, 'w', encoding='utf-8') as file:
            json.dump(transactions, file, indent=4, ensure_ascii=False)
        print(f"Data saved successfully to {DATA_FILE}")
    except Exception as e:
        print(f"Error saving data: {e}")


def load_transactions():
    """
    Load transactions from JSON file.
    If file doesn't exist, return empty list.
    
    Returns:
        list: List of transactions from file, or empty list if file doesn't exist
    """
    try:
        # Check if file exists
        if os.path.exists(DATA_FILE):
            with open(DATA_FILE, 'r', encoding='utf-8') as file:
                transactions = json.load(file)
            print(f"Data loaded successfully from {DATA_FILE}")
            return transactions
        else:
            print(f"{DATA_FILE} not found, starting with empty list")
            return []
    except Exception as e:
        print(f"Error loading data: {e}")
        return []


def delete_data_file():
    """
    Delete the JSON data file (used when clearing all transactions).
    """
    try:
        if os.path.exists(DATA_FILE):
            os.remove(DATA_FILE)
            print(f"{DATA_FILE} deleted")
    except Exception as e:
        print(f"Error deleting file: {e}")
