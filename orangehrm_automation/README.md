# OrangeHRM Selenium Automation Framework

## Overview

This project is a Selenium WebDriver automation framework built using Python and Pytest to automate testing of the OrangeHRM application.

The framework follows the Page Object Model (POM) design pattern to improve code maintainability, reusability, and readability.

## Technologies Used

- Python 3.11+
- Selenium WebDriver
- Pytest
- WebDriver Manager
- Page Object Model (POM)
- Chrome Browser

---

## Project Structure

```text
orangehrm_automation/
│
├── pages/
│   ├── login_page.py
│   └── dashboard_page.py
│
├── tests/
│   ├── test_login.py
│   ├── test_dashboard.py
│   └── test_logout.py
│
├── utils/
│   └── driver_factory.py
│
├── screenshots/
├── reports/
│
├── conftest.py
├── requirements.txt
└── README.md
```

---

## Prerequisites

Make sure the following software is installed:

- Python 3.11 or later
- Google Chrome
- Git
- Visual Studio Code (recommended)

Verify installation:

```powershell
python --version
git --version
```

---

## Clone Repository

```powershell
git clone <your-repository-url>
cd orangehrm_automation
```

---

## Create Virtual Environment

### Windows PowerShell

```powershell
python -m venv venv
```

---

## Activate Virtual Environment

### PowerShell

```powershell
.\venv\Scripts\Activate.ps1
```

Expected result:

```powershell
(venv) PS C:\Project\orangehrm_automation>
```

### Command Prompt (CMD)

```cmd
venv\Scripts\activate.bat
```

---

## Install Dependencies

```powershell
pip install -r requirements.txt
```

Verify installed packages:

```powershell
pip list
```

---

## Required Packages

requirements.txt

```text
selenium
pytest
webdriver-manager
pytest-html
pytest-xdist
```

---

## Run Tests

### Run All Tests

```powershell
pytest -v
```

### Run Login Test

```powershell
pytest tests/test_login.py -v
```

### Run Dashboard Test

```powershell
pytest tests/test_dashboard.py -v
```

### Run Logout Test

```powershell
pytest tests/test_logout.py -v
```

### Show Print Statements

```powershell
pytest -v -s
```

---

## Generate HTML Report

Install plugin:

```powershell
pip install pytest-html
```

Generate report:

```powershell
pytest --html=reports/report.html
```

---

## Run Tests in Parallel

Install plugin:

```powershell
pip install pytest-xdist
```

Run:

```powershell
pytest -n auto
```

---

## Test Environment

Application URL:

```text
https://opensource-demo.orangehrmlive.com/web/index.php/auth/login
```

Default Test Credentials:

```text
Username: Admin
Password: admin123
```

---

## Current Test Coverage

### Login Module

- Verify valid user login
- Verify dashboard page is displayed

### Dashboard Module

- Verify dashboard loads successfully
- Verify user reaches dashboard after login

### Planned Scenarios

- Logout
- Open PIM Module
- Add Employee
- Search Employee
- Edit Employee
- Delete Employee
- Open Admin Module
- Add User
- Delete User
- Data-Driven Testing
- Screenshots on Failure
- Logging
- HTML Reports
- GitHub Actions CI/CD

---

## Run Framework From Scratch

### 1. Clone repository

```powershell
git clone <repo-url>
```

### 2. Open project

```powershell
cd orangehrm_automation
```

### 3. Create virtual environment

```powershell
python -m venv venv
```

### 4. Activate virtual environment

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```powershell
pip install -r requirements.txt
```

### 6. Execute tests

```powershell
pytest -v
```

---

## Author

QA Automation Framework developed for Selenium WebDriver practice using Python, Pytest, and Page Object Model.