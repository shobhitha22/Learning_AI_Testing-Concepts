# Selenium_POM_Advanced_AI

This project is a reusable Selenium + Java + TestNG Page Object Model example with Salesforce login scenarios.

## Features

- Maven-based project structure
- Browser configuration via `src/test/resources/config.properties`
- Page Object Model for login behavior
- XPath-based locators only
- Reusable framework support for WebDriver setup and teardown
- Two test classes: valid login and invalid login

## Run tests

```bash
mvn test
```

## Required environment variables for live validation

```bash
export SALESFORCE_USERNAME="your_username"
export SALESFORCE_PASSWORD="your_password"
```

On Windows PowerShell:

```powershell
$env:SALESFORCE_USERNAME="your_username"
$env:SALESFORCE_PASSWORD="your_password"
```

> The valid-login test is intentionally skipped when credentials are not configured.
