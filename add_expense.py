#!/usr/bin/env python3
"""
Convenience script for adding expenses programmatically
Run with: python3 add_expense.py --amount 45.50 --category Travel --description "Airfare" --vendor Delta
"""

import argparse
import sys
import os

# Add parent directory to path to import main
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from main import ExpenseReporter


def main():
    parser = argparse.ArgumentParser(
        description='Quickly add a single expense to the expense reporter'
    )
    parser.add_argument('--amount', type=float, required=True,
                       help='Expense amount')
    parser.add_argument('--category', type=str, required=True,
                       help='Expense category')
    parser.add_argument('--description', type=str, required=True,
                       help='Expense description')
    parser.add_argument('--vendor', type=str, default=None,
                       help='Vendor name (optional)')
    parser.add_argument('--date', type=str, default=None,
                       help='Expense date (YYYY-MM-DD, optional)')
    parser.add_argument('--file', type=str, default='expenses.json',
                       help='Storage file (default: expenses.json)')
    
    args = parser.parse_args()
    
    if args.amount <= 0:
        print("Error: Amount must be positive.")
        sys.exit(1)
    
    reporter = ExpenseReporter(args.file)
    reporter.add_expense(args.amount, args.category, args.description,
                         date=args.date, vendor=args.vendor)
    
    print(f"\n✓ Expense added successfully!")
    print(f"  Amount: ${args.amount}")
    print(f"  Category: {args.category}")
    print(f"  Description: {args.description}")
    print(f"  Vendor: {args.vendor if args.vendor else 'N/A'}")
    print(f"\nTotal expenses: {len(reporter.expenses)}")
    
    # Print summary
    summary = reporter.get_summary()
    print(f"\nTotal Amount: ${summary['total_amount']:.2f}")
    print(f"Total Count: {summary['total_count']}")


if __name__ == '__main__':
    main()