# Project 2: Selenium Login Automation with Pytest

## Overview
This project automates login functionality using Python, Selenium WebDriver, and Pytest.

## Application Under Test
[The Internet - Login Page](https://the-internet.herokuapp.com/login)

## Tools and Technologies
- Python
- Selenium WebDriver
- Pytest
- Pytest HTML Reports
- Git and GitHub

## Test Scenarios

| Test Case | Description | Expected Result |
|---|---|---|
| TC01 | Valid username and password | Login successful |
| TC02 | Valid username and invalid password | Login rejected |
| TC03 | Invalid username and valid password | Login rejected |

## How to Run

Install dependencies from the repository's main folder:

```bash
pip install -r requirements.txt
```

Run tests from the repository's main folder:

```bash
pytest -v project-2-pytest-automation/test_login_pytest.py
```

Generate an HTML report:

```bash
pytest -v project-2-pytest-automation/test_login_pytest.py --html=report.html --self-contained-html
```

## Test Results
All three automated test cases passed successfully.

## Learning Outcomes
- Writing automated test cases using Pytest
- Using fixtures for browser setup and teardown
- Applying assertions and explicit waits
- Generating HTML test reports

## Author
Saurav Wagle