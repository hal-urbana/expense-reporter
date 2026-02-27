#!/usr/bin/env python3
"""
Configuration file for Expense Reporter
Define your default settings here
"""

# Default storage file path
DEFAULT_STORAGE_FILE = 'expenses.json'

# Default export filename
DEFAULT_EXPORT_FILE = 'expenses.csv'

# Supported expense categories (suggestions)
SUPPORTED_CATEGORIES = [
    'Travel',
    'Meals',
    'Equipment',
    'Marketing',
    'Office Supplies',
    'Utilities',
    'Software',
    'Training',
    'Services',
    'Other'
]

# Custom vendor suggestions (optional)
CUSTOM_VENDORS = {
    'Travel': ['Delta', 'United', 'Southwest', 'American', 'Uber', 'Lyft', 'Hertz', 'Budget'],
    'Meals': ['The Office', 'Joe\'s Restaurant', 'Olive Garden', 'Subway', 'Starbucks'],
    'Equipment': ['Dell', 'HP', 'Logitech', 'Amazon', 'Best Buy', 'Newegg'],
    'Marketing': ['Google', 'Facebook', 'Twitter', 'LinkedIn', 'Canva', 'Adobe'],
    'Office Supplies': ['Staples', 'Office Depot', 'Amazon', 'OfficeMax'],
    'Software': ['Microsoft', 'Adobe', 'Salesforce', 'Slack', 'Zoom', 'Dropbox'],
    'Utilities': ['Comcast', 'Verizon', 'AT&T', 'Spectrum'],
    'Training': ['LinkedIn Learning', 'Coursera', 'Udemy', 'Pluralsight'],
    'Services': ['Upwork', 'Fiverr', 'Google AdWords', 'Facebook Ads', 'Google Ads'],
    'Other': ['General', 'Miscellaneous', 'Other']
}

# Report configuration
REPORT_CONFIG = {
    'format': 'text',
    'include_summary': True,
    'include_totals': True,
    'sort_by': 'category',
    'sort_order': 'descending'
}

# CLI configuration
CLI_CONFIG = {
    'default_mode': 'interactive',
    'auto_save': True,
    'confirm_deletes': False,
    'show_timestamps': True
}


# Export configuration
EXPORT_CONFIG = {
    'csv_format': True,
    'include_ids': True,
    'include_vendors': True,
    'sort_by_date': True,
    'date_format': '%Y-%m-%d',
    'decimal_separator': '.',
    'thousands_separator': ','
}


# Validation configuration
VALIDATION_CONFIG = {
    'amount_min': 0.01,
    'amount_max': 1000000.00,
    'description_min_length': 1,
    'description_max_length': 100,
    'category_min_length': 1,
    'category_max_length': 50,
    'required_fields': ['amount', 'category', 'description']
}


def get_vendor_suggestions(category: str) -> list:
    """Get vendor suggestions for a specific category."""
    return CUSTOM_VENDORS.get(category, ['Generic', 'N/A'])


def validate_expense_data(expense: dict) -> tuple[bool, str]:
    """Validate expense data against configuration."""
    for field in VALIDATION_CONFIG['required_fields']:
        if field not in expense or not expense[field]:
            return False, f"Missing required field: {field}"
    
    amount = expense.get('amount', 0)
    if not isinstance(amount, (int, float)) or amount <= VALIDATION_CONFIG['amount_min']:
        return False, f"Invalid amount: {amount}"
    
    description = expense.get('description', '')
    if len(description) < VALIDATION_CONFIG['description_min_length'] or \
       len(description) > VALIDATION_CONFIG['description_max_length']:
        return False, f"Description length must be between {VALIDATION_CONFIG['description_min_length']} and {VALIDATION_CONFIG['description_max_length']} characters"
    
    return True, "Valid"


if __name__ == '__main__':
    print("Expense Reporter Configuration")
    print("=" * 50)
    print(f"Default Storage File: {DEFAULT_STORAGE_FILE}")
    print(f"Default Export File: {DEFAULT_EXPORT_FILE}")
    print(f"Supported Categories: {len(SUPPORTED_CATEGORIES)}")
    print(f"Report Sort By: {REPORT_CONFIG['sort_by']} ({REPORT_CONFIG['sort_order']})")
    print("=" * 50)