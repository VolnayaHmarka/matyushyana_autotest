# Unit 4: Diagnostics & Test Coverage Justification
​
**Student Name:** Yana Matyush
**Stack:** Python
**Repository:** https://github.com/a1qa-education/Y.MATYUSH
​
## Part 1. Suite execution triage
| Test | Observed over N runs (e.g. 10/10 passed, 6/10 passed) | Status in the Allure report | Root cause category | Evidence (run, step, screenshot) | Action taken or proposed |
| :--- | :--- | :--- | :--- | :--- | :--- |
| TC1 | 0/10 passed| Failed | test defect| ![Allure report for Test #1](evidence/tc1_allure_report.png)| Include in the password 1 cyrillic character and 1 letter of the email|
| TC2 | 10/10 passed| Passed| | ![Allure report for Test #2](evidence/tc2_allure_report.png)| |
| TC3 | 0/10 passed| Broken| test defect| ![Allure report for Test #3](evidence/tc3_allure_report.png)| Adjust locator for accept_cookies_button by adding space after the comma in the name: page.get_by_role("button", name="Not really, no", exact=True)|
| TC4 | 0/10 passed| Failed| race condition| ![Allure report for Test #4](evidence/tc4_allure_report.png)| Remove the hardocoded wait_for_delay(TIMER_DELAY_MS) and check the timer with Playwright's except() ![Allure report for Test #4 after fix](evidence/tc4_allure_report_after_fix.png)|
​
## Part 2. Testing pyramid (TC2)
TC2 passes, but it takes a significant part of the suite's execution time.
1. Why can a passing test like this still be an anti-pattern, even though it matches the specification?
Answer: A passing test like this can still be an anti-pattern because it checks all 10 domain extensions on the most expensive UI layer and it takes several seconds instead of milliseconds. Such checks can be fragile if any other element on the page change: all 10 checks can be failed but the exact domain logic is still correct.
2. How would you distribute its checks across the testing pyramid to keep 100% requirements coverage and reduce execution time?
   - Unit / component layer: what moves here and why?
   - API layer: what should be checked here?
   - UI layer: how many checks (negative and positive) remain, and which?

   - Unit layer: all 10 domains plus not without domain
   - API layer: 1-2 checks with different domains
   - UI layer: 1 positive test (choose any domain from the existing ones) and 1 negative check (try to click "Next" button without choosing the domain in a dropdown list)
​
## Part 3. Requirements coverage
For each test, compare the steps of its specification (from the MCP server) with what the test code actually verifies. Is every step verified? List every step that no test verifies, and explain what you would do about it.
TC4: step 2 is missed. There is no checks that timer value increases by 1 second every second.
I would add sequence of expect(main_page.timer_locator()).to_have_text(<a value of a second>, timeout=2000)  for changing of several ticks in a row. 
