# Jira Test Case Generator - Test Plan

## 1. Objective

Verify that the Streamlit application can accept a request for one Jira issue, securely retrieve its details, generate template-based test cases with the configured LLM, and show the result in chat. Confirm that Ollama is the default provider and Groq is called only when explicitly selected or when Ollama is unavailable.

## 2. Scope

Test the Chat and Settings screens, Jira issue-key parsing and REST integration, loading `templates/Testcase Creator.md`, Ollama/Groq selection and fallback, local settings persistence, user-visible errors, and credential handling.

Out of scope: creating or editing Jira issues, publishing generated cases to Jira, multi-ticket batch generation, production deployment, and judging the LLM's wording beyond required content and structure.

## 3. Test Setup

- Run the app locally with the configured Streamlit command and verify the expected Ollama service at `http://localhost:11434` with model `llama3.2` already available. Do not pull or download the model during testing.
- Use mocked Jira and LLM HTTP responses for repeatable automated tests. Keep live Jira, Ollama, and Groq checks optional and explicitly invoked.
- For live checks, load credentials from a local `.env` file or the Settings screen as implemented. Use test credentials with minimum required access; use dummy values in automated tests.
- Add `.env` and any local credential/config file to `.gitignore`. Never commit, print, log, or include credential values in screenshots, test output, or this plan. Keep a `.env.example` limited to variable names and placeholder values if one is needed.
- Use an isolated temporary location for tests that exercise settings persistence, so real local settings are not overwritten.

## 4. Test Cases

| ID | Priority | Area | Test and expected result |
| --- | --- | --- | --- |
| TP-01 | P1 | Settings | On first launch, Ollama is selected with endpoint `http://localhost:11434` and model `gemma3:1b`; no model download is attempted. |
| TP-02 | P1 | Settings | Save valid Jira URL and email, then reload Settings; non-secret values persist and the API token remains masked. |
| TP-03 | P1 | Security | Confirm `.env` and local credential/config files are ignored by Git. No secret values appear in tracked files, logs, errors, or UI text. |
| TP-04 | P1 | Chat | Submit a natural-language request containing one issue key (for example, `create test cases for QA-102`); parse the key and begin the Jira fetch. |
| TP-05 | P1 | Chat | Submit a message with no valid Jira key; show a clear request for a valid issue key and make no Jira or LLM request. |
| TP-06 | P2 | Chat | Submit a message containing multiple issue keys; do not silently generate for an arbitrary issue. Ask the user to submit one key at a time. |
| TP-07 | P1 | Jira | With a mocked successful Jira response, pass the issue summary, description, and available acceptance criteria to generation. |
| TP-08 | P1 | Jira | For 401/403, 404, timeout, or network failure, show a useful non-sensitive error; do not call either LLM. |
| TP-09 | P2 | Jira | When description or acceptance criteria are absent, continue with available issue fields and clearly avoid inventing missing requirements. |
| TP-10 | P1 | Template | Load `templates/Testcase Creator.md` and include its structure/instructions in the generation request alongside the fetched issue content. |
| TP-11 | P1 | Template | If the template is missing or empty, show an actionable error and do not send an incomplete prompt to an LLM. |
| TP-12 | P1 | Ollama | With Ollama selected and reachable, call the local `gemma3:1b` model and render its response in the chat. Do not call Groq. |
| TP-13 | P1 | Provider | With Groq explicitly selected and a valid test API key configured, call Groq without first calling Ollama. |
| TP-14 | P1 | Fallback | With Ollama selected but unavailable (for example, connection refused or timeout), call Groq once if a key is configured and show the generated response. |
| TP-15 | P1 | Fallback | When Ollama is unavailable and no Groq key is configured, show a clear setup/service error without exposing secrets or crashing. |
| TP-16 | P2 | Fallback | When Ollama succeeds, verify Groq is never called. Jira, parsing, or template errors must not trigger Groq fallback. |
| TP-17 | P1 | Chat | For a successful end-to-end request, show the generated test cases in the conversation and retain the user's request and response for the current session. |
| TP-18 | P2 | Errors | For malformed/unavailable LLM responses or provider API errors, show a useful error and keep the chat usable for another request. |

## 5. Execution Strategy

1. Run unit tests for issue-key parsing, settings load/save, template loading, provider selection, and fallback decisions using temporary files and mocked HTTP calls.
2. Run integration tests with mocked Jira and LLM responses to verify request fields, prompt assembly, and error handling without network credentials.
3. Run Streamlit UI checks for both screens, validation messages, masked secrets, chat submission, loading/error states, and generated response rendering.
4. Optionally run manual live smoke tests with the local Ollama service and authorized Jira/Groq test credentials. Verify Ollama-first and explicit-Groq paths separately; never use production secrets in automated tests.

## 6. Exit Criteria

- All P1 automated tests pass; P2 behavior is tested or documented as deferred.
- Successful generation includes the Jira summary and available description/acceptance criteria, follows the local template, and displays in chat.
- Groq is never called when Ollama succeeds or when the failure is unrelated to Ollama availability.
- No real credential is present in Git-tracked files or emitted in application/test output.
- Jira, LLM, and configuration failures are handled without an unhandled application crash.