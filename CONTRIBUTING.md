# Contributing to Expense Reporter

Thank you for your interest in contributing to the Expense Reporter project! This project is maintained by USM Labs and is used for internal business expense tracking, development, and testing.

## Development Environment

### Prerequisites

- Python 3.7 or higher
- Git
- Basic understanding of Python and CLI tools

### Setup

1. Fork or clone the repository:
   ```bash
   git clone http://192.168.10.42/hal/expense-reporter.git
   cd expense-reporter
   ```

2. Create a feature branch:
   ```bash
   git checkout -b feature/your-feature-name
   ```

3. Make your changes

4. Test your changes:
   ```bash
   python3 main.py --interactive
   # Ensure all features work correctly
   ```

5. Commit your changes (following the commit message convention below)

6. Push to your fork and create a merge request on GitLab

## Code Style Guidelines

### Python Style

- Follow PEP 8 guidelines
- Use meaningful variable and function names
- Add docstrings for all functions and classes
- Handle exceptions appropriately
   - Never use `except: pass` - always specify the exception type

### CLI Argument Formatting

- Use argparse for command-line argument parsing
- Follow Python CLI conventions
   - `--flag` for boolean flags
   - `--option value` for string/number arguments
- Provide helpful error messages

### File Organization

```
expense-reporter/
├── main.py              # Main script
├── .gitignore           # Git ignore patterns (if needed)
├── README.md            # Documentation
├── EXAMPLES.md          # Usage examples
├── CONTRIBUTING.md      # This file
├── config.py            # Configuration
└── tests/               # Unit tests (future)
```

## Commit Guidelines

Follow these principles for commit messages:

- Use clear, descriptive messages
- Start with a verb (Present tense)
- Keep commits focused and atomic
- Reference related issues or features

**Good examples:**
```
- Add CSV export functionality
- Improve error handling for invalid amounts
- Add vendor field support
- Enhance report formatting with color-coded output
```

**Bad examples:**
```
Fixed stuff
Updates
Changes
```

## New Features

When adding new features, please:

1. Update relevant documentation files
2. Add usage examples to EXAMPLES.md
3. Consider backward compatibility
4. Test the feature thoroughly
5. Update this CONTRIBUTING.md if the guidelines change

Suggested features to consider:
- Additional export formats (PDF, Excel)
- Filter and search expenses
- Expense categorization suggestions
- Recurring expense tracking
- Integration with accounting software
- Multi-currency support

## Bug Reports

When reporting bugs:

1. Provide clear, descriptive issue titles
2. Include steps to reproduce
3. Include expected vs actual behavior
4. Include error messages or output snippets
5. If possible, provide a way to reproduce the bug

**Example issue:**
```
Title: Amount validation not working for negative numbers

Steps to reproduce:
1. Run: python3 main.py --add -50 Travel "Error"

Expected: Clear error message
Actual: Expense accepted with negative amount
```

## Feature Requests

When requesting features:

1. Describe the desired functionality
2. Explain why it would be useful
3. Provide examples of potential use cases
4. Mention any relevant constraints or limitations

## Pull Request Process

1. Push your changes to your fork
2. Create a merge request on GitLab
3. Include a clear title and description
4. Reference relevant issues with `#issue_number`
5. Respond to review comments and make requested changes
6. Ensure CI passes (if applicable)

**PR Title Convention:**
```
feat: [description]
fix: [description]
docs: [description]
test: [description]
refactor: [description]
```

## Testing

When making changes:

1. Test manually in interactive mode
2. Test command-line functionality
3. Test edge cases (negative amounts, empty descriptions, etc.)
4. Test report generation
5. Test CSV export
6. Test with different storage files

## Documentation Updates

Documentation should be updated when:

1. New features are added
2. Existing features are changed
3. Bug fixes are made
4. Usage patterns or best practices change

Update the following files:
- README.md - Main documentation
- EXAMPLES.md - Usage examples
- This file - If contribution guidelines change

## Support and Questions

For questions about:
- How to use the tool

- [README.md](README.md) - Documentation
- [EXAMPLES.md](EXAMPLES.md) - Usage examples

For questions about:
- Contributing or development

- Contact Hal at hal@usmlabs.com
- Ask in the team Slack: #all-usmlabs

## Code Review Process

1. All changes must be reviewed
2. Reviewers will check:
   - Code quality and style
   - Correctness and functionality
   - Documentation completeness
   - Security considerations
   - Error handling

3. Address review comments
4. Get approval before merging

## Release Process

Releases will be managed by the maintainers. When releasing:

1. Version numbers will be updated
2. Documentation will be updated
3. Changes will be committed to main branch
4. Release notes will be created

## Quick Checklist

Before submitting your contribution, ensure you've:

- [ ] Read and understood the contribution guidelines
- [ ] Made changes in a feature branch
- [ ] Tested your changes thoroughly
- [ ] Added appropriate documentation
- [ ] Updated existing examples if needed
- [ ] Followed code style guidelines
- [ ] Added commit messages following conventions
- [ ] Created a clear and descriptive merge request

## Translation and Localization

If you're interested in adding support for other languages:

1. Consider internationalization (i18n) best practices
2. Translate all user-facing strings
3. Update help text and error messages
4. Ensure proper character encoding (UTF-8)

## License

By contributing, you agree that your contributions will be licensed under the same license as the project (internal use license with USM Labs).

## Getting Started

Ready to contribute? Great! Here's your first task:

- Review the code in `main.py`
- Identify a small enhancement or bug fix to make
- Implement and test it
- Document your changes
- Submit a PR

Don't hesitate to ask if you need help!

---

**Happy Contributing! 🚀**

For issues or questions, contact Hal at hal@usmlabs.com