#!/bin/bash
# Example script showing how to use the Expense Reporter
# Run: bash examples.sh

# Go to project directory
cd "$(dirname "$0")"

echo "=== Expense Reporter Examples ==="
echo ""

# Example 1: Interactive mode
echo "Example 1: Running in interactive mode"
echo "---------------------------------------"
python3 main.py

echo ""
echo "Press Enter to continue..."
read

# Example 2: Add a single expense
echo ""
echo "Example 2: Adding a single expense"
echo "------------------------------------"
python3 main.py --add 45.50 Travel "Airfare to client meeting" --vendor Southwest
echo ""

# Example 3: Generate a summary
echo ""
echo "Example 3: Displaying summary"
echo "------------------------------"
python3 main.py --summary
echo ""

# Example 4: Export to CSV
echo ""
echo "Example 4: Exporting to CSV"
echo "---------------------------"
python3 main.py --export
echo "Check 'expenses.csv' file"

echo ""
echo "=== End of Examples ==="