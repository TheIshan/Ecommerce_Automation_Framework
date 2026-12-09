# E-commerce Automation Framework

A Python-based e-commerce test automation framework built using Selenium WebDriver and Pytest, following the Page Object Model (POM) design pattern.

## Tech Stack

- Python
- Selenium WebDriver
- Pytest
- Pytest-HTML
- Page Object Model (POM)

## Key Features

- Login test automation
- Add-to-cart functionality testing
- Cart validation
- End-to-end checkout testing
- Data-driven testing using Pytest parameterization
- Reusable Pytest fixtures
- Configuration management
- Logging
- Automatic screenshots on test failure
- HTML test reports
- Cross-browser execution (Chrome, Firefox, Edge)

## Project Structure

```text
Ecommerce_Automation_Framework/
│
├── demos/
├── pages/
├── test_data/
├── tests/
├── utilities/
│
├── config.py
├── conftest.py
├── main.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation

Clone the repository:

```bash
git clone https://github.com/TheIshan/Ecommerce_Automation_Framework.git
```

Navigate to the project directory:

```bash
cd Ecommerce_Automation_Framework
```

Create and activate a virtual environment (Windows):

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

Install dependencies:

```powershell
python -m pip install -r requirements.txt
```

## Running Tests

Run all tests using Chrome (default):

```bash
pytest -v
```

Run tests on specific browsers:

```bash
pytest -v --browser chrome
pytest -v --browser firefox
pytest -v --browser edge
```

## HTML Test Reports

Create the reports directory:

```powershell
New-Item -ItemType Directory -Force reports
```

Generate a browser-specific HTML report:

```bash
pytest -v --browser chrome --html=reports/chrome_report.html --self-contained-html
```

## Test Execution Results

| Browser | Result |
|---|---|
| Chrome | 6 Passed |
| Firefox | 6 Passed |
| Microsoft Edge | 6 Passed |
| **Total** | **18 Successful Test Executions** |

## Application Under Test

[SauceDemo](https://www.saucedemo.com/)

## Author

Ishan

GitHub: https://github.com/TheIshan