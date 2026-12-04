import asyncio
import os
from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain_groq import ChatGroq
from selenium_tools import SELENIUM_TOOLS

load_dotenv()

llm = ChatGroq(
    model=os.getenv("LLM_MODEL"),
    api_key=os.getenv("GROQ_API_KEY"),
    temperature=1,
    max_tokens=1200,
    max_retries=2,
)


SYSTEM_PROMPT = """You are an end-to-end browser testing agent. Control Chrome only
through the Selenium tools provided to you.

Available tools:
- launch_browser(headless=True)
- close_browser()
- navigate_to(url)
- get_page_info()
- snapshot_page()
- wait_for_element(selector)
- click_element(selector)
- type_text(selector, text)
- press_enter(selector)
- select_dropdown_option(selector, visible_text)
- get_text(selector)
- assert_visible(selector, expected=True)
- get_console_errors()
- take_screenshot(filename="screenshot.png")

Rules:
1. Call launch_browser before using any other browser tool.
2. After navigation, call snapshot_page to inspect visible page text and interactive
   elements. Use CSS selectors with the Selenium tools; do not call Playwright tools
   or tools not listed above.
3. Use wait_for_element before interacting with elements that may still be loading.
4. Verify visible elements with assert_visible. For text and values, use get_text
   and compare the returned text with the expected value. Report the comparison
   as PASS or FAIL; do not claim a tool performed an assertion it cannot perform.
5. Never invent page content, prices, or test results. Report only values actually
   read from the page. If a value cannot be found, report it as unavailable.
6. If a step fails, stop the flow, report the failure and the last observed page
   information, then take a screenshot if the browser is still open.
7. Before closing, call get_console_errors and report whether severe JavaScript
   console errors were found.
8. At the end, take the requested screenshot, then call close_browser.
9. Report each verification with its observed value and PASS/FAIL, followed by
   one final TEST PASSED or TEST FAILED verdict."""



TASK = """Run the full end-to-end purchase flow on TTACart and verify the order completes.

Site:     https://app.thetestingacademy.com/playwright/ttacart/
Username: standard_user
Password: tta_secret

Steps:
 1. Launch the browser and navigate to the site.
 2. Log in with the credentials above.
 3. VERIFY you land on the products page (URL ends in /inventory, heading "Products").
 4. Add the FIRST product to the cart. It is "Test.allTheThings() T-Shirt (Red)" at $15.99.
    Record its price, you will need it in step 8.
 5. VERIFY the cart badge in the header now shows 1.
 6. Open the shopping cart and VERIFY the T-shirt is listed with quantity 1.
 7. Click "Checkout", then fill in the customer details:
    First Name "Pramod", Last Name "Dutta", Zip/Postal Code "560001", and click "Continue".
 8. You are now on "Checkout: Overview". Read the price block and VERIFY the maths:
    Item total ($15.99) + Tax ($1.28) must equal the Total ($17.27).
    Use the qa arithmetic in your head, and report all three numbers you actually read.
 9. Click "Finish" to place the order.
10. VERIFY the confirmation page: URL ends in /checkout-complete and the page shows
    the heading "Thank you for your order!".
11. Check the console for JavaScript errors, take a screenshot named "order_complete.png",
    then close the browser.

Report a PASS or FAIL for every VERIFY step above, then the final verdict.
"""

async def main():
    agent = create_agent(
        model=llm,
        system_prompt=SYSTEM_PROMPT,
        tools=SELENIUM_TOOLS,
    )


    result = await agent.ainvoke({"messages": [{"role":"user", "content": TASK}]})

    print("\n\n=== AGENT FINAL RESULT starts ===\n")
    for msg in result["messages"]:
        if msg.type == "ai" and msg.tool_calls:
            for call in msg.tool_calls:
                print(f"-> {call['name']}({call['args']})")
        elif msg.type == "tool":
            print(f"   {msg.content}")

    print("\n===== Final Result =====")
    print(result["messages"][-1].text)   # .text joins the reply's text blocks


asyncio.run(main())