#!/usr/bin/env python3
"""
Web Interface for Expense Reporter
Flask-based web application with interactive expense management
"""

import os
import json
import csv
from datetime import datetime
from flask import Flask, render_template, request, redirect, url_for, flash

app = Flask(__name__)
app.secret_key = 'usm-labs-secret-key'  # Change this in production

# Configuration
DEFAULT_STORAGE = 'expenses.json'

def load_expenses(filename=None):
    """Load expenses from JSON file"""
    if filename is None:
        filename = DEFAULT_STORAGE

    if not os.path.exists(filename):
        return []

    try:
        with open(filename, 'r') as f:
            return json.load(f)
    except (json.JSONDecodeError, IOError):
        return []

def save_expenses(expenses, filename=None):
    """Save expenses to JSON file"""
    if filename is None:
        filename = DEFAULT_STORAGE

    with open(filename, 'w') as f:
        json.dump(expenses, f, indent=2)

def summary_data(expenses):
    """Calculate summary data"""
    categories = {}
    total_amount = 0.0
    total_count = len(expenses)

    for expense in expenses:
        category = expense.get('category', 'Uncategorized')
        if category not in categories:
            categories[category] = {'amount': 0.0, 'count': 0, 'expenses': []}

        categories[category]['amount'] += float(expense['amount'])
        categories[category]['count'] += 1
        categories[category]['expenses'].append(expense)

        total_amount += float(expense['amount'])

    # Sort categories by amount (descending)
    sorted_categories = dict(
        sorted(categories.items(), key=lambda x: x[1]['amount'], reverse=True)
    )

    return {
        'total_amount': round(total_amount, 2),
        'total_count': total_count,
        'categories': sorted_categories,
        'categories_list': list(sorted_categories.keys())
    }

# Routes
@app.route('/')
def index():
    """Main dashboard"""
    expenses = load_expenses()
    data = summary_data(expenses)
    return render_template('index.html', expenses=expenses, summary=data)

@app.route('/add', methods=['GET', 'POST'])
def add_expense():
    """Add a new expense"""
    if request.method == 'POST':
        try:
            expense = {
                'expense_id': datetime.now().strftime('%Y-%m-%d_%H%M%S') + '_' + str(hash(str(datetime.now())))[-10:],
                'amount': float(request.form['amount']),
                'category': request.form['category'],
                'description': request.form['description'],
                'date': request.form['date'],
                'vendor': request.form.get('vendor', 'N/A')
            }

            expenses = load_expenses()
            expenses.append(expense)
            save_expenses(expenses)

            flash('Expense added successfully!', 'success')
            return redirect(url_for('index'))
        except (ValueError, KeyError):
            flash('Error adding expense. Please check your input.', 'error')

    return redirect(url_for('index'))

@app.route('/delete/<expense_id>')
def delete_expense(expense_id):
    """Delete an expense"""
    expenses = load_expenses()
    expenses = [e for e in expenses if e['expense_id'] != expense_id]
    save_expenses(expenses)
    flash(f'Expense deleted successfully!', 'success')
    return redirect(url_for('index'))

@app.route('/export/csv')
def export_csv():
    """Export expenses to CSV"""
    expenses = load_expenses()
    if not expenses:
        flash('No expenses to export.', 'error')
        return redirect(url_for('index'))

    filename = f'expenses_export_{datetime.now().strftime("%Y%m%d")}.csv'
    with open(filename, 'w', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=['expense_id', 'amount', 'category', 'description', 'date', 'vendor'])
        writer.writeheader()
        writer.writerows(expenses)

    flash(f'Exported {len(expenses)} expenses to {filename}', 'success')
    return redirect(url_for('index'))

@app.route('/summary')
def summary():
    """Show summary page"""
    expenses = load_expenses()
    data = summary_data(expenses)
    return render_template('summary.html', summary=data)

# Templates directory
def get_template_dir():
    """Get templates directory path"""
    # Try common locations
    locations = [
        os.path.join(os.path.dirname(__file__), 'templates'),
        os.path.join(os.path.dirname(__file__), '../templates')
    ]
    for loc in locations:
        if os.path.exists(loc):
            return loc
    return '.templates'  # Create if needed

# Ensure templates directory exists
template_dir = get_template_dir()
if not os.path.exists(template_dir):
    os.makedirs(template_dir)

# Add templates directory to Flask's template path
import sys
if template_dir not in sys.path:
    sys.path.insert(0, template_dir)

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)