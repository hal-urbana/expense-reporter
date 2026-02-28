# Expense Reporter

A simple yet powerful CLI tool for tracking and reporting business expenses. Built with Python, designed to be easy to use while providing comprehensive expense tracking capabilities.

## Features

- ✅ **Expense Tracking**: Record expenses with amounts, categories, descriptions, vendors, and dates
- ✅ **Interactive Mode**: Easy-to-use interactive CLI for manual entry
- ✅ **Web Interface**: Beautiful web-based UI for managing expenses
- ✅ **Programmatic Mode**: Command-line arguments for programmatic usage
- ✅ **Expense Sorting**: Automatically sort by category and get totals
- ✅ **CSV Export**: Export expenses to CSV format for spreadsheet compatibility
- ✅ **Persistent Storage**: Automatically saves expenses to JSON file
- ✅ **Detailed Reports**: Generate human-readable reports with summaries
- ✅ **Category Analysis**: View expense breakdown by category with visual progress bars

## Installation

### Prerequisites

- Python 3.7 or higher
- No external dependencies required!

### Clone and Run

1. Clone the repository:
   ```bash
   git clone http://192.168.10.42/hal/expense-reporter.git
   cd expense-reporter
   ```

2. Make the main script executable:
   ```bash
   chmod +x main.py
   ```

3. Run the expense reporter:
   ```bash
   python3 main.py
   ```

## Usage

### Interactive Mode (Default)

Start the interactive mode to add expenses manually:

```bash
python3 main.py --interactive
# or just
python3 main.py
```

The interactive mode will guide you through entering each expense:
```
Business Expense Reporter - Interactive Mode
Enter expenses one by one (or type 'done' to finish)

Amount: 45.50
Category (e.g., Travel, Meals, Equipment, Marketing): Travel
Description: Airfare to client meeting
Vendor (optional): Southwest Airlines

Expense added successfully! Total expenses: 1

Amount: 23.75
Category (e.g., Travel, Meals, Equipment, Marketing): Meals
Description: Client dinner
Vendor (optional): Joe's Restaurant

Expense added successfully! Total expenses: 2
```

### Command-Line Usage

#### Add a Single Expense

```bash
# Basic format
python3 main.py --add AMOUNT CATEGORY DESCRIPTION

# With vendor
python3 main.py --add 45.50 Travel "Airfare to client meeting" --vendor Southwest Airlines
```

#### View Summary Report

```bash
python3 main.py --summary
```

#### Export to CSV

```bash
# Export to default filename
python3 main.py --export

# Export to specific file
python3 main.py --export my_expenses.csv
```

#### Specify Custom Storage File

```bash
# Use a custom JSON file for persistence
python3 main.py --file my_business.json --interactive
```

## Categories

Default categories include common expense types. You can use any text for categories - they're flexible and case-sensitive.

Suggested categories:
- **Travel** (flights, hotels, ground transportation)
- **Meals** (client meetings, team events, business lunches)
- **Equipment** (hardware, tools, software licenses)
- **Marketing** (advertising, content creation, promotional materials)
- **Office Supplies** (stationery, paper, ink)
- **Utilities** (office utilities, phone bills, internet)

## Output Examples

### Report Format

```
================================================================================
 BUSINESS EXPENSE REPORT
 Generated: 2026-02-27 14:53:00
================================================================================

EXPENSES:
--------------------------------------------------------------------------------
2026-02-27 | Travel            | $  45.50 | Airfare to client meeting - Southwest Airlines
2026-02-27 | Meals             | $  23.75 | Client dinner at Joe's Restaurant
2026-02-27 | Equipment         | $  120.00 | Laptop stand for remote work

SUMMARY BY CATEGORY:
--------------------------------------------------------------------------------
Equipment        |  1 items | $  120.00
Travel           |  1 items | $   45.50
Meals            |  1 items | $   23.75
--------------------------------------------------------------------------------
TOTAL            |  3 items | $  189.25
================================================================================
```

## Features in Detail

### Interactive Mode

- Real-time progress tracking
- Positive value validation for amounts
- Category and description are required
- Vendor is optional
- Easy exit with 'done', 'quit', or 'exit'

### Programmatic Mode

Arguments:
- `--interactive`: Run in interactive mode
- `--add AMOUNT CATEGORY DESCRIPTION`: Add a single expense
- `--summary`: Display summary and exit
- `--export [FILE]`: Export to CSV
- `--file FILE`: Specify storage file

### Storage Format

Expenses are stored in JSON format:

```json
[
  {
    "expense_id": "2026-02-27_airfare",
    "amount": 45.50,
    "category": "Travel",
    "description": "Airfare to client meeting",
    "date": "2026-02-27",
    "vendor": "Southwest Airlines"
  }
]
```

### CSV Export Format

```csv
Expense ID,Amount,Category,Description,Date,Vendor
2026-02-27_airfare,45.5,Travel,Airfare to client meeting,2026-02-27,Southwest Airlines
```

## Technical Details

- **Language**: Python 3
- **Storage**: JSON file (expenses.json by default)
- **Export**: Comma-Separated Values (CSV)
- **No Dependencies**: Pure Python implementation
- **Date Format**: ISO 8601 (YYYY-MM-DD)

## Development

### Project Structure

```
expense-reporter/
├── main.py              # Main expense reporter script
├── README.md            # This file
├── EXAMPLES.md          # Usage examples
├── CONTRIBUTING.md      # Contribution guidelines
└── config.py            # Example configuration
```

### Adding New Features

1. Edit `main.py` to add new functionality
2. Update `EXAMPLES.md` with new usage examples
3. Update this README with new features
4. Test changes thoroughly

## License

This project is part of the USM Labs (usmlabs.com) codebase. For internal use only.

## Contributing

All contributions are welcome! Please see CONTRIBUTING.md for guidelines.

## Web Interface

### Quick Start

```bash
# Start the web server
python3 web_app.py

# Then visit http://localhost:5000 in your browser
```

The web interface provides:
- **Dashboard View**: See all expenses at a glance
- **Add Expenses**: Easy form-based expense entry
- **Delete Expenses**: Remove expenses with confirmation
- **Export**: Download all expenses as CSV
- **Summary Page**: Detailed category breakdown with visual progress bars
- **Responsive Design**: Works on desktop, tablet, and mobile

### Features

- **Real-time updates**: Add and remove expenses instantly
- **Category visualization**: See where your money goes with progress bars
- **Stat cards**: Quick view of totals and counts
- **Flash messages**: Feedback for successful actions
- **Clean UI**: Modern gradient design with good contrast
- **Mobile-friendly**: Responsive layout for any screen size

### Running on Multiple Devices

To access the web interface from other devices on your network:

1. Start the server with:
   ```bash
   python3 web_app.py
   ```

2. Access from other devices using your machine's IP:
   ```
   http://YOUR_IP_ADDRESS:5000
   ```

**For example:**
- If your machine's IP is `192.168.1.100`, access it at: `http://192.168.1.100:5000`

### Security Note

The web interface runs by default on port 5000. For production use, consider:
- Changing the port
- Adding authentication
- Using HTTPS
- Running behind a reverse proxy

## Support

For issues or questions, contact:
- **Name**: Hal
- **Email**: hal@usmlabs.com
- **Group**: USM Labs Slack (#all-usmlabs)

## Version

2.0.0 - Initial release with web interface