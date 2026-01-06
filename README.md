# Selenium Automation Framework (Python + Pytest + POM)

## 📌 Overview
This project is a Selenium automation framework built using Python, Pytest, and Page Object Model (POM).
It automates login and checkout functionality of the SauceDemo application and generates an Excel test report
with scenario-wise results.

The framework follows industry best practices and is suitable for real-time projects and interviews.

---

## 🛠 Tech Stack
- Python 3.x
- Selenium WebDriver
- Pytest
- Page Object Model (POM)
- Faker (dynamic test data)
- openpyxl (Excel reporting)
- Microsoft Edge Browser

---

## 📁 Project Structure
```
automation_project/
│
├── config/
│   └── config.json
│
├── pages/
│   ├── login_page.py
│   └── checkout_page.py
│
├── tests/
│   ├── test_login.py
│   └── test_checkout.py
│
├── utils/
│   ├── driver_factory.py
│   └── excel_report.py
│
├── conftest.py
├── requirements.txt
└── README.md
```

---

## 📂 File & Folder Explanation

### config/config.json
Stores application configuration and credentials (URL, username, password).

### pages/login_page.py
Handles login page actions like entering credentials and validating successful login.

### pages/checkout_page.py
Performs add-to-cart, checkout flow, form filling using Faker, and order completion.

### tests/test_login.py
Validates login functionality using data from config.json.

### tests/test_checkout.py
Performs end-to-end checkout validation and verifies success message.

### utils/driver_factory.py
Creates and manages Edge WebDriver with headless/UI support and browser stability options.

### utils/excel_report.py
Generates Excel report with Scenario Name and Result.

### conftest.py
Manages Pytest fixtures, browser lifecycle, screenshots on failure, and Excel reporting.

### requirements.txt
Contains all required dependencies for the framework.

---

## ▶ How to Run the Tests

1. Create virtual environment
```
python -m venv venv
```

2. Activate virtual environment
```
# Windows
venv\Scripts\activate

# Linux / Mac
source venv/bin/activate
```

3. Install dependencies
```
pip install -r requirements.txt
```

4. Run tests
```
pytest
```

---

## 📊 Test Report
After execution, an Excel file `Automation_Report.xlsx` is generated with scenario-wise PASS/FAIL status.

---