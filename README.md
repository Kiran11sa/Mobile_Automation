# Mobile Automation Testing Framework

## Project Overview

This project is a Python-based Mobile Automation Testing Framework developed using Appium and PyTest. It is designed to automate mobile application test scenarios on Android devices with a reusable, scalable, and maintainable framework architecture.

## Technology Stack

- **Programming Language:** Python
- **Mobile Automation:** Appium
- **Test Framework:** PyTest
- **Automation Client:** Appium-Python-Client
- **Design Pattern:** Page Object Model (POM)
- **Reporting:** Allure Reports
- **Logging:** Python Logging
- **Version Control:** Git & GitHub

## Framework Features

- Page Object Model (POM) architecture.
- Reusable methods for mobile element interactions.
- Centralized configuration management.
- Explicit waits and synchronization handling.
- Logging and exception handling.
- PyTest-based test execution.
- Allure test reporting.
- Modular and maintainable framework structure.

## Project Structure

```text
Mobile_Automation/
│
├── config/
│
├── src/
│   └── mobile_framework/
│       ├── pages/
│       ├── utilities/
│       └── logging/
│
├── tests/
│
├── reports/
│
├── .gitignore
├── pyproject.toml
├── pytest.ini
├── requirements.txt
└── README.md
```

*Note: Update this structure to match your actual repository folders.*

## Prerequisites

- Python 3.x
- Node.js and npm
- Appium Server
- Android SDK
- Android device or emulator
- Appium UiAutomator2 driver

## Installation

Clone the repository:

```bash
git clone https://github.com/Kiran11sa/Mobile_Automation.git
```

Navigate to the project:

```bash
cd Mobile_Automation
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate the virtual environment (Windows):

```bash
.venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Execution

Start the Appium server and connect your Android device.

Verify device connectivity:

```bash
adb devices
```

Execute test cases:

```bash
pytest
```

## Reporting

Generate Allure results:

```bash
pytest --alluredir=reports/allure-results
```

Generate and open the report:

```bash
allure serve reports/allure-results
```

## Future Enhancements

- iOS automation support.
- Parallel test execution.
- CI/CD integration.
- Enhanced test data management.

## Author

**Kiran Kodigela**

GitHub: https://github.com/Kiran11sa

**Project:** Mobile Automation Testing Framework
