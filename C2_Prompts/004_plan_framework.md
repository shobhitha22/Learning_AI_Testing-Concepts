I’ll inspect the existing learning workspace for any Maven, Selenium, or TestNG structure, then I’ll turn your prompt into a concrete implementation plan and call out the few decisions the implementation will need.

Search complete: Inspect automation workspace

Searched codebase for "Maven Java Selenium TestNG automation Salesforce Page Object Model", 3 results

Searched for files matching `**/*maven*`, no matches

Searched for files matching `**/*java*`, no matches

Searched for files matching `**/*selenium*`, no matches

Searched for files matching `**/*testng*`, no matches

Searched for files matching `**/*pom.xml`, no matches

Searched for files matching `**/*Salesforce*`, no matches

Searched for files matching `**/*PageObject*`, no matches

No matches found. Your search pattern might be excluded completely by either the search.exclude settings or .*ignore files.
If you believe that it should have results, you can check into the .*ignore files and the exclude setting (here are some excluded patterns for reference:[**/node_modules,**/bower_components,**/*.code-search]).
Then if you want to include those files you can call the tool again by setting "includeIgnoredFiles" to true.

No matches found. Your search pattern might be excluded completely by either the search.exclude settings or .*ignore files.
If you believe that it should have results, you can check into the .*ignore files and the exclude setting (here are some excluded patterns for reference:[**/node_modules,**/bower_components,**/*.code-search]).
Then if you want to include those files you can call the tool again by setting "includeIgnoredFiles" to true.

Searched for files matching `**/*`, 6 matches

Read 

Read 

Read 

Read 

Read memory

The workspace is currently a notes repository, not an existing Java project. I also found two prompt constraints that need a deliberate choice before implementation: “only XPath” conflicts with the example’s `@id` locators, and “2 scripts only” conflicts with the required Maven project setup and reusable framework classes.

Analyzing your answers...

The requested framework name is `Selenium_POM_Advanced_AI`. I’ll base the plan on a complete, reusable Maven project, with credentials externalized in a properties file, XPath expressions only, and normal login behavior including valid, invalid, and remember-me coverage; CAPTCHA/MFA bypass is explicitly out of scope.

Created memory file 

## Understanding

You want an enterprise-grade Salesforce login automation framework named `Selenium_POM_Advanced_AI` using:

- Java
- Selenium WebDriver
- Maven
- TestNG
- Page Object Model with PageFactory
- XPath locators only
- Valid and invalid login coverage
- Remember-me validation
- Explicit waits instead of `Thread.sleep()`
- Structured exception handling
- Externalized credentials
- Two TestNG test classes
- One reusable login Page Object
- Maven project structure

I interpret “only XPath” as using XPath expressions in `@FindBy`, including attributes such as `@id`, while avoiding Selenium `By.id()`, `By.name()`, CSS selectors, and other locator APIs.

## Plan

1. Create the project `Selenium_POM_Advanced_AI` with a standard Maven directory structure.
2. Add `pom.xml` with pinned Selenium, TestNG, WebDriverManager, compiler, and Surefire dependencies.
3. Add configuration for:
   - Salesforce login URL
   - Browser
   - Explicit wait timeout
   - Username placeholder
   - Password placeholder
4. Add shared framework support for:
   - WebDriver initialization
   - Test setup and teardown
   - Explicit waits
   - Browser cleanup
   - Exception reporting
5. Create one `LoginPage` class using:
   - PageFactory
   - `@FindBy(xpath = "...")`
   - Constructor initialization
   - Reusable login, remember-me, and validation methods
6. Create two TestNG classes:
   - `ValidLoginTest`: verifies page readiness, valid credentials, remember-me behavior, and successful navigation.
   - `InvalidLoginTest`: verifies invalid username/password scenarios and Salesforce error messages.
7. Ensure all page-object and test methods use structured exception handling or explicit exception declarations.
8. Exclude:
   - `Thread.sleep()`
   - CSS selectors
   - Direct ID/name locators
   - Hard-coded credentials
   - CAPTCHA or MFA bypass
9. Verify with:
   - `mvn test`
   - Compilation checks
   - Static searches for prohibited practices
   - Execution using authorized credentials from configuration

A valid-login test will require real authorized Salesforce credentials and an agreed post-login verification element or URL.