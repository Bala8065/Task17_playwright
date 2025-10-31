Here’s a complete **README.md** for your Playwright + Allure Zen Portal automation project 👇

---

```markdown
# 🧪 Zen Portal Automation (Playwright + Pytest + Allure)

## 📋 Overview
This project automates **login and logout functionalities** of the [Zen Portal](https://v2.zenclass.in/login) using:
- **Microsoft Playwright (Python)**
- **Pytest**
- **Page Object Model (POM)**
- **Allure HTML Reporting**
- **Python OOPs concepts**
- **Selenium-style exception handling**

---

## 📁 Project Structure
```

zen_playwright_allure_project/
│
├── pages/
│   ├── base_page.py          # Common helper methods & explicit waits
│   ├── login_page.py         # Zen Portal login page object
│   └── dashboard_page.py     # Zen Portal dashboard (logout) page object
│
├── tests/
│   └── test_login.py         # All test cases (login/logout validations)
│
├── requirements.txt          # Dependencies list
└── README.md                 # Project documentation (this file)

````

---

## ⚙️ Installation & Setup

### 1️⃣ Clone or Extract the Project
Unzip or clone this repository:
```bash
unzip zen_playwright_allure_project.zip
cd zen_playwright_allure_project
````

### 2️⃣ Install Required Packages

```bash
pip install -r requirements.txt
```

### 3️⃣ Install Playwright Browsers

```bash
playwright install
```

---

##  Running the Tests

###  Run All Tests

```bash
pytest -q --alluredir=allure-results
```

###  Generate Allure HTML Report

#### Option 1: View in Browser (serve automatically)

```bash
allure serve allure-results
```

#### Option 2: Generate Static HTML Report

```bash
allure generate allure-results -o allure-report --clean
```

Then open:

```
allure-report/index.html
```

---

##  Test Cases Covered

| Test Case ID | Scenario               | Description                                   |
| ------------ | ---------------------- | --------------------------------------------- |
| TC-01        | Successful Login       | Validate valid user credentials allow login   |
| TC-02        | Unsuccessful Login     | Verify error message for invalid password     |
| TC-03        | Validate Input Fields  | Ensure username & password fields are visible |
| TC-04        | Validate Submit Button | Verify submit button is visible & enabled     |
| TC-05        | Logout Functionality   | Verify logout returns user to login page      |

---

##  Key Features

* **Explicit Waits** for UI stability
* **Page Object Model (POM)** separation for maintainability
* **Allure Reporting** for interactive HTML results
* **Python OOP & Exception Handling** for robust error management
* **Headless Browser Execution** (customizable)

---

##  Tech Stack

* **Language:** Python 3.10+
* **Automation Tool:** Playwright
* **Testing Framework:** Pytest
* **Reporting:** Allure
* **Design Pattern:** Page Object Model

---

##  Example Run Commands

Run tests and open Allure report:

```bash
pytest -q --alluredir=allure-results
allure serve allure-results
```

Run tests and generate both Allure + Pytest HTML report:

```bash
pytest -q --alluredir=allure-results --html=pytest_report.html
```

---

## Credentials Used

> ⚠️ Default credentials are used for testing.
> Replace them in `tests/test_login.py` if needed:

```python
VALID_USERNAME = "****@*****"
VALID_PASSWORD = "*******"
```

---

## Output Reports

* `allure-results/` — Allure raw results (JSON, attachments)
* `allure-report/` — Generated HTML report
* `pytest_report.html` — Optional Pytest HTML output

---

## Troubleshooting

**Issue:** `Element not found`
**Fix:** Increase timeout in `wait_for()` in `BasePage`.

**Issue:** `allure` not recognized
**Fix:** Install Allure commandline:

```bash
npm install -g allure-commandline
```

or download from [https://docs.qameta.io/allure/](https://docs.qameta.io/allure/)

---

## Author

**Balakumar**
Automation Test Engineer
