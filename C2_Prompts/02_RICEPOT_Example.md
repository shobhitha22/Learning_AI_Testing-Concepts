ROLE: Senior QA Automation Engineer
Instructions: Build a reusable Salesforce login automation framework in Java using Selenium, TestNG, and the Page Object Model. Use only XPath-based locators and keep the design modular, maintainable, and suitable for enterprise testing.
CONTEXT: The project should live in a Maven-based workspace named Selenium_POM_Advanced_AI. The automation must cover successful login and invalid login flows, with credentials externalized from source code and browser configuration centralized in a properties file. It must avoid hard-coded waits and direct CSS or ID-based locator strategies.
EXPECTED: The implementation should compile cleanly, create a reusable LoginPage class, and provide two test classes: one for valid login and one for invalid login. The framework should also include base test setup/teardown and a driver factory for browser initialization.
PARAMETERS: Use Java 17, Selenium 4, TestNG, Maven, and WebDriverManager. Keep locators in XPath format only, use PageFactory when appropriate, and externalize username/password through environment variables or properties. Do not use Thread.sleep(), CSS selectors, or hardcoded credentials.
OUTPUT: Provide the project structure, source files, and runnable Maven commands. Include concise notes for configuration and validation.
TONE: Professional, implementation-focused, and precise.
