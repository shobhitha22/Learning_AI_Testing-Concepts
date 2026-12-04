"""Simple synchronous Selenium tools for a LangChain agent."""

from functools import wraps
from pathlib import Path

from langchain.tools import tool
from selenium import webdriver
from selenium.common.exceptions import TimeoutException, WebDriverException
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select, WebDriverWait


_driver = None
_WAIT_SECONDS = 10


def _needs_browser(fn):
    @wraps(fn)
    def wrapper(*args, **kwargs):
        if _driver is None:
            return "Error: Browser is not open. Call launch_browser first."
        try:
            return fn(*args, **kwargs)
        except TimeoutException:
            return "Timeout: The page element did not reach the requested state."
        except WebDriverException as exc:
            return f"Browser error: {str(exc).splitlines()[0]}"
        except (ValueError, LookupError) as exc:
            return f"Error: {exc}"

    return wrapper


@tool
def launch_browser(headless: bool = True) -> str:
    """Start Chrome. Call this before using the other browser tools."""
    global _driver

    if _driver is not None:
        return "Browser is already open."

    options = webdriver.ChromeOptions()
    options.set_capability("goog:loggingPrefs", {"browser": "ALL"})
    if headless:
        options.add_argument("--headless=new")
    options.add_argument("--window-size=1280,900")

    try:
        _driver = webdriver.Chrome(options=options)
    except WebDriverException as exc:
        return f"Could not launch Chrome: {str(exc).splitlines()[0]}"

    return f"Chrome launched ({'headless' if headless else 'visible'} mode)."


@tool
def close_browser() -> str:
    """Close Chrome and release the browser session. Call this when finished."""
    global _driver

    if _driver is None:
        return "No browser is open."

    try:
        _driver.quit()
    except WebDriverException as exc:
        return f"Browser close error: {str(exc).splitlines()[0]}"
    finally:
        _driver = None

    return "Browser closed."


@tool
@_needs_browser
def navigate_to(url: str) -> str:
    """Open an HTTP or HTTPS URL in Chrome."""
    if not url.startswith(("https://", "http://")):
        raise ValueError("URL must start with http:// or https://.")

    _driver.get(url)
    return f"Opened {_driver.current_url}"


@tool
@_needs_browser
def get_page_info() -> str:
    """Return the current page URL and title."""
    return f"URL: {_driver.current_url}\nTitle: {_driver.title}"


@tool
@_needs_browser
def snapshot_page() -> str:
    """Return visible page text and interactive element labels to inspect before acting."""
    body_text = _driver.find_element(By.TAG_NAME, "body").text
    elements = _driver.find_elements(
        By.CSS_SELECTOR,
        "a, button, input, textarea, select",
    )

    descriptions = []
    for element in elements[:60]:
        label = (
            element.get_attribute("aria-label")
            or element.get_attribute("placeholder")
            or element.text
            or element.get_attribute("value")
            or ""
        ).strip()
        if label:
            descriptions.append(f"{element.tag_name}: {label}")

    result = body_text
    if descriptions:
        result += "\n\nInteractive elements:\n" + "\n".join(descriptions)

    return result[:6000] or "Page has no visible text."


@tool
@_needs_browser
def wait_for_element(selector: str) -> str:
    """Wait until a CSS selector matches a visible element."""
    WebDriverWait(_driver, _WAIT_SECONDS).until(
        EC.visibility_of_element_located((By.CSS_SELECTOR, selector))
    )
    return f"Element is visible: {selector}"


@tool
@_needs_browser
def click_element(selector: str) -> str:
    """Click the first visible element matching a CSS selector."""
    element = WebDriverWait(_driver, _WAIT_SECONDS).until(
        EC.element_to_be_clickable((By.CSS_SELECTOR, selector))
    )
    element.click()
    return f"Clicked element: {selector}"


@tool
@_needs_browser
def type_text(selector: str, text: str) -> str:
    """Replace the contents of an input or textarea selected by CSS."""
    element = WebDriverWait(_driver, _WAIT_SECONDS).until(
        EC.visibility_of_element_located((By.CSS_SELECTOR, selector))
    )
    element.clear()
    element.send_keys(text)
    return f"Entered text in: {selector}"


@tool
@_needs_browser
def press_enter(selector: str) -> str:
    """Press Enter in the element selected by CSS, often to submit a form."""
    element = _driver.find_element(By.CSS_SELECTOR, selector)
    element.send_keys(Keys.ENTER)
    return f"Pressed Enter in: {selector}"


@tool
@_needs_browser
def select_dropdown_option(selector: str, visible_text: str) -> str:
    """Select an option by visible text from a native HTML select element."""
    dropdown = Select(_driver.find_element(By.CSS_SELECTOR, selector))
    dropdown.select_by_visible_text(visible_text)
    return f"Selected {visible_text!r} in {selector}"


@tool
@_needs_browser
def get_text(selector: str) -> str:
    """Return visible text from the first element matching a CSS selector."""
    element = WebDriverWait(_driver, _WAIT_SECONDS).until(
        EC.visibility_of_element_located((By.CSS_SELECTOR, selector))
    )
    return element.text.strip() or "Element has no visible text."


@tool
@_needs_browser
def assert_visible(selector: str, expected: bool = True) -> str:
    """Check visibility of a CSS-selected element and return PASS or FAIL."""
    elements = _driver.find_elements(By.CSS_SELECTOR, selector)
    actual = bool(elements) and elements[0].is_displayed()
    result = "PASS" if actual == expected else "FAIL"
    return f"{result}: {selector} visible={actual}, expected={expected}"


@tool
@_needs_browser
def get_console_errors() -> str:
    """Return severe JavaScript errors recorded in Chrome's browser console."""
    entries = _driver.get_log("browser")
    errors = [
        entry["message"]
        for entry in entries
        if entry.get("level") == "SEVERE"
    ]
    if not errors:
        return "No severe browser console errors."
    return "\n".join(errors)


@tool
@_needs_browser
def take_screenshot(filename: str = "screenshot.png") -> str:
    """Save a screenshot under the screenshots folder."""
    safe_name = Path(filename).name
    if not safe_name.lower().endswith(".png"):
        safe_name += ".png"

    screenshot_dir = Path("screenshots")
    screenshot_dir.mkdir(parents=True, exist_ok=True)
    screenshot_path = screenshot_dir / safe_name

    if not _driver.save_screenshot(str(screenshot_path)):
        return "Error: Screenshot could not be saved."

    return f"Screenshot saved to {screenshot_path.resolve()}"


SELENIUM_TOOLS = [
    launch_browser,
    close_browser,
    snapshot_page,
    navigate_to,
    get_page_info,
    wait_for_element,
    click_element,
    type_text,
    press_enter,
    select_dropdown_option,
    get_text,
    assert_visible,
    get_console_errors,
    take_screenshot,
]