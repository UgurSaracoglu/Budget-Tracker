# ===== BUDGET TRACKER - MAIN APPLICATION =====
# Simple personal finance management tool

import tkinter as tk
from ui import BudgetTrackerUI


def main():
    """
    Main function that initializes and runs the Budget Tracker application.
    """
    # Create the root window
    window = tk.Tk()
    
    # Initialize the UI
    app = BudgetTrackerUI(window)
    
    # Start the main loop
    window.mainloop()


if __name__ == "__main__":
    main()
