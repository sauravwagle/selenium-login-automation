# Project 3 – E-commerce Website Testing

## Project Overview
This project focuses on manual and automated testing of the SauceDemo e-commerce website.

## Website Under Test
https://www.saucedemo.com/

## Tools & Technologies
- Python
- Selenium WebDriver
- Pytest
- pytest-html
- PyCharm

## Test Scenarios
1. Verify successful login.
2. Verify product sorting by price.
3. Verify adding a product to the shopping cart.
4. Verify completing the checkout process.

## Test Results
- Total automated test cases: 4
- Passed: 4
- Failed: 0

## Project Files
- `test_ecommerce.py` – Selenium automation scripts
- `test_cases.md` – Manual test cases
- `bug_report.md` – Bug report documentation
- `report.html` – HTML execution report

## How to Run
Install dependencies:

```bash
python -m pip install selenium pytest pytest-html
```

Run automated tests:

```bash
python -m pytest -v test_ecommerce.py
```

Generate HTML report:

```bash
python -m pytest -v test_ecommerce.py --html=report.html --self-contained-html
```

## Conclusion
All four automated test cases passed successfully during the recorded test execution.
