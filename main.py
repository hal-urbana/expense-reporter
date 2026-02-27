#!/usr/bin/env python3
"""
Expense Reporter - Business Expense Tracking System
A simple yet powerful CLI tool for tracking and reporting business expenses.
"""

import json
import os
from datetime import datetime
from typing import List, Dict


class ExpenseEntry:
    """Represents a single expense entry."""
    
    def __init__(self, amount: float, category: str, description: str, 
                 date: str = None, vendor: str = None, expense_id: str = None):
        self.amount = amount
        self.category = category
        self.description = description
        self.date = date or datetime.now().strftime('%Y-%m-%d')
        self.vendor = vendor or 'N/A'
        self.expense_id = expense_id or f"{self.date}_{hash(self.description)}"
    
    def to_dict(self) -> Dict:
        """Convert expense to dictionary."""
        return {
            'expense_id': self.expense_id,
            'amount': self.amount,
            'category': self.category,
            'description': self.description,
            'date': self.date,
            'vendor': self.vendor
        }
    
    def __str__(self) -> str:
        return f"{self.date} | {self.category:15s} | ${self.amount:8.2f} | {self.description[:40]}"


class ExpenseReporter:
    """Main class for expense reporting and management."""
    
    def __init__(self, storage_file: str = 'expenses.json'):
        self.storage_file = storage_file
        self.expenses: List[ExpenseEntry] = []
        self.load_expenses()
    
    def load_expenses(self) -> None:
        """Load expenses from storage file."""
        if os.path.exists(self.storage_file):
            try:
                with open(self.storage_file, 'r') as f:
                    data = json.load(f)
                    self.expenses = [ExpenseEntry(**entry) for entry in data]
            except Exception as e:
                print(f"Warning: Could not load expenses: {e}")
    
    def save_expenses(self) -> None:
        """Save expenses to storage file."""
        data = [expense.to_dict() for expense in self.expenses]
        with open(self.storage_file, 'w') as f:
            json.dump(data, f, indent=2)
    
    def add_expense(self, amount: float, category: str, description: str,
                    date: str = None, vendor: str = None) -> ExpenseEntry:
        """Add a new expense."""
        expense = ExpenseEntry(amount, category, description, date, vendor)
        self.expenses.append(expense)
        self.save_expenses()
        return expense
    
    def get_summary(self) -> Dict:
        """Get expense summary by category."""
        summary = {}
        for expense in self.expenses:
            if expense.category not in summary:
                summary[expense.category] = {'amount': 0.0, 'count': 0}
            summary[expense.category]['amount'] += expense.amount
            summary[expense.category]['count'] += 1
        
        total = sum(e['amount'] for e in summary.values())
        summary['total_amount'] = total
        summary['total_count'] = len(self.expenses)
        
        return summary
    
    def generate_report(self) -> str:
        """Generate a text report of all expenses."""
        if not self.expenses:
            return "No expenses recorded."
        
        report = []
        report.append("=" * 80)
        report.append(" BUSINESS EXPENSE REPORT")
        report.append(f" Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        report.append("=" * 80)
        report.append("")
        
        # Expense list
        report.append("EXPENSES:")
        report.append("-" * 80)
        for expense in self.expenses:
            report.append(str(expense))
        report.append("")
        
        # Summary
        summary = self.get_summary()
        report.append("SUMMARY BY CATEGORY:")
        report.append("-" * 80)
        
        # Filter out totals from the category summary
        categories = {k: v for k, v in summary.items() if k not in ['total_amount', 'total_count']}
        
        if categories:
            sorted_categories = sorted(categories.items(),
                                      key=lambda cat_data: cat_data[1]['amount'],
                                      reverse=True)
            for category, data in sorted_categories:
                report.append(f"{category:20s} | {data['count']:4d} items | ${data['amount']:10.2f}")
        else:
            report.append("No categories listed.")
        
        report.append("-" * 80)
        report.append(f"{'TOTAL':20s} | {summary['total_count']:4d} items | ${summary['total_amount']:10.2f}")
        report.append("=" * 80)
        
        return '\n'.join(report)
    
    def export_csv(self, filename: str = 'expenses.csv') -> None:
        """Export expenses to CSV format."""
        if not self.expenses:
            print("No expenses to export.")
            return
        
        with open(filename, 'w') as f:
            f.write("Expense ID,Amount,Category,Description,Date,Vendor\n")
            for expense in self.expenses:
                f.write(f"{expense.expense_id},{expense.amount},{expense.category},"
                       f"\"{expense.description}\",{expense.date},{expense.vendor}\n")


def interactive_mode():
    """Run in interactive mode."""
    reporter = ExpenseReporter()
    print("Business Expense Reporter - Interactive Mode")
    print("Enter expenses one by one (or type 'done' to finish)\n")
    
    while True:
        try:
            amount = float(input("Amount: ").strip())
            if amount <= 0:
                print("Amount must be positive.")
                continue
            
            category = input("Category (e.g., Travel, Meals, Equipment, Marketing): ").strip()
            if not category:
                print("Category is required.")
                continue
            
            description = input("Description: ").strip()
            if not description:
                description = "No description"
            
            vendor = input("Vendor (optional): ").strip()
            
            reporter.add_expense(amount, category, description, vendor=vendor)
            print(f"Expense added successfully! Total expenses: {len(reporter.expenses)}\n")
        
        except ValueError:
            user_input = input("Amount must be a number. Try again or 'done' to finish: ").strip()
            if user_input.lower() in ['done', 'quit', 'exit']:
                break
            continue
    
    print(reporter.generate_report())


def main():
    """Main entry point with CLI argument parsing."""
    import argparse
    
    parser = argparse.ArgumentParser(
        description='Business Expense Reporter - Track and report business expenses'
    )
    parser.add_argument(
        '-i', '--interactive',
        action='store_true',
        help='Run in interactive mode'
    )
    parser.add_argument(
        '-a', '--add',
        nargs='+',
        help='Add a single expense (usage: --add AMOUNT CATEGORY "DESCRIPTION")'
    )
    parser.add_argument(
        '-s', '--summary',
        action='store_true',
        help='Display summary and exit'
    )
    parser.add_argument(
        '-e', '--export',
        metavar='FILE',
        help='Export expenses to CSV file'
    )
    parser.add_argument(
        '-f', '--file',
        metavar='FILE',
        help='Specify expense storage file'
    )
    
    args = parser.parse_args()
    
    if args.file:
        reporter = ExpenseReporter(args.file)
    else:
        reporter = ExpenseReporter()
    
    if args.interactive:
        interactive_mode()
    elif args.add:
        # Parse add command arguments
        # Format: -a AMOUNT CATEGORY DESCRIPTION [--vendor VENDOR]
        if len(args.add) < 3:
            print("Error: --add requires at least AMOUNT, CATEGORY, and DESCRIPTION")
            sys.exit(1)

        amount = float(args.add[0])
        category = args.add[1]
        description = ' '.join(args.add[2:])

        # Check if next arg starts with --vendor
        vendor = None
        if len(args.add) > 3 and args.add[3].startswith('--'):
            vendor = args.add[3].replace('--', '', 1)
            if len(args.add) > 4:
                vendor += ' ' + ' '.join(args.add[4:])

        reporter.add_expense(amount, category, description, vendor=vendor)
        print(reporter.generate_report())
    elif args.summary or args.export:
        print(reporter.generate_report())
    else:
        # Default to interactive mode
        interactive_mode()


if __name__ == '__main__':
    main()