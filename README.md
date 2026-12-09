
# E-commerce Automation Framework

## Project Overview
An automated testing framework for the SauceDemo
e-commerce application using Python, Selenium WebDriver
and Pytest.

## Tech Stack
- Python
- Selenium WebDriver
- Pytest
- Pytest HTML
- Page Object Model (POM)

## Features
- Login test automation
- Add to cart testing
- Cart validation
- Checkout flow testing
- Data-driven testing
- Pytest fixtures
- Configuration management
- Logging
- Screenshots on test failure
- HTML test reports
- Cross-browser execution

## Installation

1. Clone the repository.
2. Create a virtual environment.
3. Install dependencies:

   pip install -r requirements.txt

## Run Tests

Run all tests:

   pytest -v

Run with Chrome:

   pytest -v --browser chrome

Run with Firefox:

   pytest -v --browser firefox

Run with Edge:

   pytest -v --browser edge

Generate HTML report:

   pytest -v --html=reports/report.html --self-contained-html
