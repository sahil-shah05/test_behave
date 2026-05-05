# Selenium Behave Framework

A Python BDD test automation framework using Selenium, Behave, and Allure targeting [demoqa.com](https://demoqa.com).

## Tech Stack

- Python 3.8+
- Selenium 4.x
- Behave (BDD runner)
- Allure (reporting)
- Requests (API testing)
- webdriver-manager (auto ChromeDriver)

## Project Structure

```
test_framework/
├── features/
│   ├── *.feature               
│   ├── steps/                  
│   └── environment.py          
├── pages/                      
├── utils/
│   ├── selenium_actions.py     
│   └── api_client.py           
├── behave.ini
└── requirements.txt
```

## Setup

**Prerequisites:** Python 3.8+, Google Chrome, [Allure CLI](https://github.com/allure-framework/allure2/releases)

```powershell
pip install -r requirements.txt
```

ChromeDriver is downloaded automatically on first run.

## Running Tests

```powershell
# Run all tests
behave features/

# Run a specific feature
behave features/checkbox.feature

# Run with Allure reporting
behave features/ -f allure_behave.formatter:AllureFormatter -o allure-results

# Open Allure report
allure serve allure-results

# Run with terminal output and Allure together
behave features/ -f pretty -f allure_behave.formatter:AllureFormatter -o allure-results
```
