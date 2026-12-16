### №1 test_check_password_policy_compliance:
**Result:** always fails on assertion ![Allure report for Test #1](evidence/tc1_allure_report.png)
![Screebshot on failure of test #1](evidence/tc1_screen_on_failure.png)
![Page source on failure of test #1](evidence/tc1_DOM_on_failure.png)

**Root cause:** test defect. Test data doesn't cover all the requirements for password: 
- Your password needs at least 1 letter of your email.
- Your password can have at least 1 cyrillic character.
These 2 requirements are mentioned under the Login form. Since the test fails on assertion for displaying Interests card after clicking the Next button, this means that the Next button is blocked because test password doesn't follow the rules.

### №2 test_check_email_domain_extensions
**Result:** always passes ![Allure report for Test #2](evidence/tc2_allure_report.png)

### №3 test_check_email_domain_extensions
**Result:** always breaks with an exception ![Allure report for Test #3](evidence/tc3_allure_report.png)
![Screebshot on failure of test #3](evidence/tc3_screen_on_failure.png)
![Page source on failure of test #3](evidence/tc3_DOM_on_failure.png)

**Root cause:** test defect. Locator for accept_cookies_button misses the space after the comma in the name.

### №4 test_check_email_domain_extensions
**Result:** race condition ![Allure report for Test #4](evidence/tc4_allure_report.png)
![Screebshot on failure of test #4](evidence/tc4_screen_on_failure.png)
![Page source on failure of test #4](evidence/tc4_DOM_on_failure.png)

**Root cause:**: The test correctly checks the initial value of 00:00:00 as specified, but it uses a hardcoded delay of TIMER_DELAY_MS = 825 ms. Combined with page load time, the total delay gets right on the boundary of the timer's 1-second change (1000 ms). This creates a race condition: on faster runs, the test can manage to read '00:00:00', whereas with the slightest network or rendering delay, the timer changes to '00:00:01'.

