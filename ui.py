# ===== USER INTERFACE COMPONENTS =====
# This file handles all GUI creation and updates

import tkinter as tk
from tkinter import messagebox, ttk
from config import *
from functions import (
    add_transaction, get_total_income, get_total_expense,
    get_balance, clear_all_transactions, format_money,
    get_all_transactions
)


class BudgetTrackerUI:
    """
    A class to manage all User Interface components and interactions
    for the Budget Tracker application.
    """
    
    def __init__(self, window):
        """
        Initialize the UI with all components.
        
        Args:
            window: The tkinter root window
        """
        self.window = window
        self.window.title(WINDOW_TITLE)
        self.window.geometry(f"{WINDOW_WIDTH}x{WINDOW_HEIGHT}")
        self.window.configure(bg=BACKGROUND_COLOR)
        
        # Create all UI components
        self.create_title()
        self.create_content_area()
        self.create_left_section()
        self.create_right_section()
        self.create_bottom_section()
        
        # Initial update
        self.update_display()
    
    
    def create_title(self):
        """Create the title section at the top of the window."""
        title_frame = tk.Frame(self.window, bg=BLACK)
        title_frame.pack(fill=tk.X, padx=PADDING_LARGE, pady=PADDING_LARGE)
        
        title_label = tk.Label(
            title_frame,
            text="BUDGET TRACKER",
            bg=BLACK,
            fg=WHITE,
            font=TITLE_FONT
        )
        title_label.pack()
    
    
    def create_content_area(self):
        """Create the main content frame that holds left and right sections."""
        self.content_frame = tk.Frame(self.window, bg=BLACK)
        self.content_frame.pack(fill=tk.BOTH, expand=True, padx=PADDING_LARGE, pady=PADDING_MEDIUM)
    
    
    def create_left_section(self):
        """Create the left section with input forms."""
        left_frame = tk.Frame(self.content_frame, bg=BLACK)
        left_frame.pack(side=tk.LEFT, fill=tk.BOTH, padx=PADDING_MEDIUM)
        
        tk.Label(left_frame, text="ADD MONEY", bg=BLACK, fg=WHITE, font=LABEL_FONT).pack()
        
        # Income section
        self.create_income_section(left_frame)
        
        # Expense section
        self.create_expense_section(left_frame)
        
        # Clear button
        self.create_clear_button(left_frame)
    
    
    def create_income_section(self, parent):
        """Create the income input fields and button."""
        income_frame = tk.LabelFrame(
            parent, text="[+] INCOME", bg=BLACK, fg=WHITE,
            font=("Arial", 10, "bold"), padx=PADDING_LARGE, pady=PADDING_LARGE
        )
        income_frame.pack(fill=tk.X, pady=PADDING_MEDIUM)
        
        tk.Label(income_frame, text="Name:", bg=BLACK, fg=WHITE, font=SMALL_FONT).pack(anchor=tk.W)
        self.income_name_entry = tk.Entry(income_frame, width=25, font=SMALL_FONT)
        self.income_name_entry.pack(fill=tk.X, pady=PADDING_SMALL)
        
        tk.Label(income_frame, text="Amount:", bg=BLACK, fg=WHITE, font=SMALL_FONT).pack(anchor=tk.W)
        self.income_amount_entry = tk.Entry(income_frame, width=25, font=SMALL_FONT)
        self.income_amount_entry.pack(fill=tk.X, pady=PADDING_SMALL)
        
        income_button = tk.Button(
            income_frame,
            text="ADD INCOME",
            bg=WHITE,
            fg=BLACK,
            font=BUTTON_FONT,
            command=self.on_add_income
        )
        income_button.pack(fill=tk.X, pady=PADDING_MEDIUM)
    
    
    def create_expense_section(self, parent):
        """Create the expense input fields and button."""
        expense_frame = tk.LabelFrame(
            parent, text="[-] EXPENSE", bg=BLACK, fg=WHITE,
            font=("Arial", 10, "bold"), padx=PADDING_LARGE, pady=PADDING_LARGE
        )
        expense_frame.pack(fill=tk.X, pady=PADDING_MEDIUM)
        
        tk.Label(expense_frame, text="Name:", bg=BLACK, fg=WHITE, font=SMALL_FONT).pack(anchor=tk.W)
        self.expense_name_entry = tk.Entry(expense_frame, width=25, font=SMALL_FONT)
        self.expense_name_entry.pack(fill=tk.X, pady=PADDING_SMALL)
        
        tk.Label(expense_frame, text="Amount:", bg=BLACK, fg=WHITE, font=SMALL_FONT).pack(anchor=tk.W)
        self.expense_amount_entry = tk.Entry(expense_frame, width=25, font=SMALL_FONT)
        self.expense_amount_entry.pack(fill=tk.X, pady=PADDING_SMALL)
        
        expense_button = tk.Button(
            expense_frame,
            text="ADD EXPENSE",
            bg=WHITE,
            fg=BLACK,
            font=BUTTON_FONT,
            command=self.on_add_expense
        )
        expense_button.pack(fill=tk.X, pady=PADDING_MEDIUM)
    
    
    def create_clear_button(self, parent):
        """Create the clear all transactions button."""
        clear_button = tk.Button(
            parent,
            text="[X] CLEAR",
            bg=BUTTON_GRAY,
            fg=WHITE,
            font=SMALL_FONT,
            command=self.on_clear_transactions
        )
        clear_button.pack(fill=tk.X, pady=PADDING_LARGE)
    
    
    def create_right_section(self):
        """Create the right section with transactions table."""
        right_frame = tk.Frame(self.content_frame, bg=BLACK)
        right_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=PADDING_MEDIUM)
        
        tk.Label(right_frame, text="TRANSACTIONS", bg=BLACK, fg=WHITE, font=LABEL_FONT).pack()
        
        # Configure table style
        style = ttk.Style()
        style.theme_use('clam')
        style.configure("Treeview", background=DARK_GRAY, foreground=WHITE,
                       fieldbackground=DARK_GRAY, font=("Arial", 10))
        style.configure("Treeview.Heading", background=BLACK, foreground=WHITE,
                       font=("Arial", 10, "bold"))
        style.map('Treeview', background=[('selected', LIGHT_GRAY)])
        
        # Create table
        self.table = ttk.Treeview(
            right_frame,
            columns=("No", "Description", "Income", "Expense"),
            height=TABLE_HEIGHT,
            show="headings"
        )
        
        # Configure columns
        self.table.heading("No", text="No")
        self.table.heading("Description", text="Description")
        self.table.heading("Income", text="Income")
        self.table.heading("Expense", text="Expense")
        
        self.table.column("No", width=COLUMN_NO_WIDTH, anchor=tk.CENTER)
        self.table.column("Description", width=COLUMN_DESCRIPTION_WIDTH, anchor=tk.W)
        self.table.column("Income", width=COLUMN_AMOUNT_WIDTH, anchor=tk.E)
        self.table.column("Expense", width=COLUMN_AMOUNT_WIDTH, anchor=tk.E)
        
        # Configure row colors
        self.table.tag_configure("income", foreground=GREEN)
        self.table.tag_configure("expense", foreground=RED)
        
        # Add scrollbar
        scrollbar = ttk.Scrollbar(right_frame, orient=tk.VERTICAL, command=self.table.yview)
        self.table.configure(yscroll=scrollbar.set)
        
        self.table.pack(fill=tk.BOTH, expand=True, pady=PADDING_MEDIUM)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
    
    
    def create_bottom_section(self):
        """Create the bottom section with summary results."""
        results_frame = tk.Frame(self.window, bg=BLACK)
        results_frame.pack(fill=tk.X, padx=PADDING_LARGE, pady=PADDING_LARGE)
        
        # Separator line
        separator = tk.Frame(results_frame, bg=WHITE, height=2)
        separator.pack(fill=tk.X, pady=PADDING_MEDIUM)
        
        # Summary information
        summary_frame = tk.Frame(results_frame, bg=BLACK)
        summary_frame.pack(fill=tk.X)
        
        self.total_income_label = tk.Label(
            summary_frame, text="Total Income: 0 ₺", bg=BLACK, fg=WHITE, font=LABEL_FONT
        )
        self.total_income_label.pack(side=tk.LEFT, padx=PADDING_LARGE)
        
        self.total_expense_label = tk.Label(
            summary_frame, text="Total Expense: 0 ₺", bg=BLACK, fg=WHITE, font=LABEL_FONT
        )
        self.total_expense_label.pack(side=tk.LEFT, padx=PADDING_LARGE)
        
        # Balance section
        balance_frame = tk.Frame(results_frame, bg=BLACK)
        balance_frame.pack(fill=tk.X, pady=PADDING_LARGE)
        
        tk.Label(balance_frame, text="BALANCE:", bg=BLACK, fg=WHITE, font=LABEL_FONT).pack(
            side=tk.LEFT, padx=PADDING_LARGE
        )
        
        self.balance_value = tk.Label(
            balance_frame, text="0 ₺", bg=BLACK, fg=WHITE, font=("Arial", 24, "bold")
        )
        self.balance_value.pack(side=tk.LEFT, padx=PADDING_MEDIUM)
    
    
    def on_add_income(self):
        """Handle income addition when button is clicked."""
        try:
            name = self.income_name_entry.get()
            amount = float(self.income_amount_entry.get())
            
            if name == "" or amount <= 0:
                messagebox.showerror("Error", "Please enter valid values!")
                return
            
            add_transaction(name, amount, "income")
            
            self.income_name_entry.delete(0, tk.END)
            self.income_amount_entry.delete(0, tk.END)
            
            self.update_display()
            
        except ValueError:
            messagebox.showerror("Error", "Please enter a valid number!")
    
    
    def on_add_expense(self):
        """Handle expense addition when button is clicked."""
        try:
            name = self.expense_name_entry.get()
            amount = float(self.expense_amount_entry.get())
            
            if name == "" or amount <= 0:
                messagebox.showerror("Error", "Please enter valid values!")
                return
            
            add_transaction(name, -amount, "expense")
            
            self.expense_name_entry.delete(0, tk.END)
            self.expense_amount_entry.delete(0, tk.END)
            
            self.update_display()
            
        except ValueError:
            messagebox.showerror("Error", "Please enter a valid number!")
    
    
    def on_clear_transactions(self):
        """Handle clear all transactions when button is clicked."""
        if messagebox.askyesno("Delete", "Are you sure you want to delete all transactions?"):
            clear_all_transactions()
            self.update_display()
    
    
    def update_display(self):
        """Refresh the entire display with current data."""
        # Clear table
        for item in self.table.get_children():
            self.table.delete(item)
        
        # Add transactions to table
        for index, transaction in get_all_transactions():
            if transaction["type"] == "income":
                self.table.insert("", "end", values=(
                    index,
                    transaction["name"],
                    f"+{format_money(transaction['amount'])} {CURRENCY}",
                    ""
                ), tags=("income",))
            else:
                self.table.insert("", "end", values=(
                    index,
                    transaction["name"],
                    "",
                    f"-{format_money(abs(transaction['amount']))} {CURRENCY}"
                ), tags=("expense",))
        
        # Update summary labels
        total_income = get_total_income()
        total_expense = get_total_expense()
        balance = get_balance()
        
        self.total_income_label.config(
            text=f"Total Income: {format_money(total_income)} {CURRENCY}"
        )
        self.total_expense_label.config(
            text=f"Total Expense: {format_money(total_expense)} {CURRENCY}"
        )
        
        # Update balance with color
        if balance >= 0:
            self.balance_value.config(
                text=f"{format_money(balance)} {CURRENCY}", fg=WHITE
            )
        else:
            self.balance_value.config(
                text=f"-{format_money(abs(balance))} {CURRENCY}", fg=RED
            )
