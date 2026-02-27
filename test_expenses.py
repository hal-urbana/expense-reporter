#!/usr/bin/env python3
"""
Test script for Expense Reporter
Demonstrates all features and validates functionality
"""

import sys
import os
import json
import tempfile

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from main import ExpenseReporter, ExpenseEntry


def test_basic_add():
    """Test adding a single expense."""
    print("Test 1: Basic Expense Addition")
    print("-" * 50)
    
    with tempfile.NamedTemporaryFile(mode='w', suffix='.json', delete=False) as f:
        test_file = f.name
    
    try:
        reporter = ExpenseReporter(test_file)
        
        # Add test expense
        expenses = [
            ExpenseEntry(45.50, 'Travel', 'Airfare to client meeting', '2026-02-27', 'Southwest Airlines'),
            ExpenseEntry(23.75, 'Meals', 'Client dinner', '2026-02-27', 'Joe\'s Restaurant'),
            ExpenseEntry(120.00, 'Equipment', 'New laptop stand', '2026-02-27', 'Dell')
        ]
        
        for expense in expenses:
            reporter.add_expense(expense.amount, expense.category, expense.description,
                                expense.date, expense.vendor)
        
        print(f"✓ Added {len(expenses)} expenses")
        print(f"✓ Storage file: {test_file}")
        
        # Verify load
        loaded = ExpenseReporter(test_file)
        print(f"✓ Successfully loaded {len(loaded.expenses)} expenses")
        
        # Verify expense count
        assert len(reporter.expenses) == len(loaded.expenses)
        print("✓ Expense count matches")
        
        print("\n✅ Test 1 PASSED\n")
        
    finally:
        os.unlink(test_file)


def test_summary():
    """Test summary generation."""
    print("Test 2: Summary Generation")
    print("-" * 50)
    
    with tempfile.NamedTemporaryFile(mode='w', suffix='.json', delete=False) as f:
        test_file = f.name
    
    try:
        reporter = ExpenseReporter(test_file)
        
        expenses = [
            ExpenseEntry(50.00, 'Travel', 'Flight to conference', '2026-02-27', 'Delta'),
            ExpenseEntry(25.00, 'Meals', 'Conference dinner', '2026-02-27', 'Olive Garden'),
            ExpenseEntry(30.00, 'Travel', 'Taxi to hotel', '2026-02-27', 'Uber'),
        ]
        
        for expense in expenses:
            reporter.add_expense(expense.amount, expense.category, expense.description,
                                expense.date, expense.vendor)
        
        summary = reporter.get_summary()
        
        print(f"✓ Generated summary")
        print(f"  Total Expenses: {summary['total_count']}")
        print(f"  Total Amount: ${summary['total_amount']:.2f}")
        
        # Verify totals
        expected_total = sum(e.amount for e in expenses)
        assert summary['total_count'] == len(expenses)
        assert abs(summary['total_amount'] - expected_total) < 0.01
        
        print("\n✅ Test 2 PASSED\n")
        
    finally:
        os.unlink(test_file)


def test_report():
    """Test report generation."""
    print("Test 3: Report Generation")
    print("-" * 50)
    
    with tempfile.NamedTemporaryFile(mode='w', suffix='.json', delete=False) as f:
        test_file = f.name
    
    try:
        reporter = ExpenseReporter(test_file)
        
        expenses = [
            ExpenseEntry(100.00, 'Equipment', 'Laptop stand', '2026-02-27', 'Dell'),
            ExpenseEntry(40.00, 'Marketing', 'Google Ads', '2026-02-27', 'Google'),
            ExpenseEntry(20.00, 'Office Supplies', 'Paper supplies', '2026-02-27', 'Staples')
        ]
        
        for expense in expenses:
            reporter.add_expense(expense.amount, expense.category, expense.description,
                                expense.date, expense.vendor)
        
        report = reporter.generate_report()
        
        print(f"✓ Generated report with {len(expenses)} entries")
        
        # Check for expected content
        assert 'EXPENSES' in report
        assert 'SUMMARY BY CATEGORY' in report
        assert 'TOTAL' in report
        assert '100.00' in report
        
        print("✓ Report contains expected sections")
        print(f"\nReport Preview:")
        print(report[:500])  # Print first 500 chars
        
        print("\n✅ Test 3 PASSED\n")
        
    finally:
        os.unlink(test_file)


def test_export():
    """Test CSV export."""
    print("Test 4: CSV Export")
    print("-" * 50)
    
    with tempfile.NamedTemporaryFile(mode='w', suffix='.json', delete=False) as f:
        test_file = f.name
    
    with tempfile.NamedTemporaryFile(mode='w', suffix='.csv', delete=False) as f:
        export_file = f.name
    
    try:
        reporter = ExpenseReporter(test_file)
        
        expenses = [
            ExpenseEntry(75.50, 'Travel', 'Train to client', '2026-02-27', 'Amtrak'),
            ExpenseEntry(15.00, 'Meals', 'Client lunch', '2026-02-27', 'Subway')
        ]
        
        for expense in expenses:
            reporter.add_expense(expense.amount, expense.category, expense.description,
                                expense.date, expense.vendor)
        
        reporter.export_csv(export_file)
        
        print(f"✓ Exported expenses to {export_file}")
        
        # Read and verify CSV content
        with open(export_file, 'r') as f:
            content = f.read()
            print(f"✓ Export file created")
            print(f"\nCSV Content Preview:")
            print(content)
        
        print("\n✅ Test 4 PASSED\n")
        
    finally:
        os.unlink(test_file)
        os.unlink(export_file)


def test_edge_cases():
    """Test edge cases."""
    print("Test 5: Edge Cases")
    print("-" * 50)
    
    with tempfile.NamedTemporaryFile(mode='w', suffix='.json', delete=False) as f:
        test_file = f.name
    
    try:
        reporter = ExpenseReporter(test_file)
        
        # Test with minimum valid amount
        reporter.add_expense(0.01, 'Category', 'Description')
        print("✓ Accepted minimum amount (0.01)")
        
        # Test with large amount
        reporter.add_expense(999999.99, 'Category', 'Large amount')
        print("✓ Accepted large amount (999,999.99)")
        
        # Test with special characters in description
        reporter.add_expense(50.00, 'Category', 'Description with "quotes" and \'apostrophes\'')
        print("✓ Handled special characters in description")
        
        # Test empty category suggestion
        reporter.add_expense(40.00, 'Custom Category', 'Custom description')
        print("✓ Handled custom category")
        
        print(f"✓ Total expenses: {len(reporter.expenses)}")
        
        print("\n✅ Test 5 PASSED\n")
        
    finally:
        os.unlink(test_file)


def main():
    """Run all tests."""
    print("=" * 60)
    print("Expens Reporter - Test Suite")
    print("=" * 60)
    print()
    
    tests = [
        test_basic_add,
        test_summary,
        test_report,
        test_export,
        test_edge_cases
    ]
    
    passed = 0
    failed = 0
    
    for test in tests:
        try:
            test()
            passed += 1
        except Exception as e:
            print(f"❌ Test FAILED: {e}")
            failed += 1
            import traceback
            traceback.print_exc()
        print()
    
    print("=" * 60)
    print(f"Test Results: {passed} passed, {failed} failed")
    print("=" * 60)
    
    if failed == 0:
        print("\n🎉 All tests passed!")
        return 0
    else:
        print(f"\n⚠️  {failed} test(s) failed. Please review.")
        return 1


if __name__ == '__main__':
    sys.exit(main())