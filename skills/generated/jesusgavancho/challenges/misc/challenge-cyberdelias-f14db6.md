---
id: challenge-cyberdelias-f14db6
name: CYBERDELIAS
description: 🤖 Assistant (2.37s) It's using AWS Amplify auth. The challenge says use_email_as_pin - let me first try registering, then signing in. Let me register an account first. 🤖 Assistant (10.23s) Tool Calls
category: misc
triggers: [cyberdelias, ai_prompt_injection, ctfd]
tools: [curl, netcat, python, file, docker]
artifacts: [.png]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-boxpwnr-traces-d420f83b1ed0
source_type: challenge
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# CYBERDELIAS

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-boxpwnr-traces-d420f83b1ed0.json` (`TECH-72CC0AD6DFA6E36E`)
**Source validation:** `imported`

## When to use

- CYBERDELIAS
- ai_prompt_injection
- Ctfd

## Steps

### 1. 🔧 Tool Result (13.91s)

🤖 Assistant (2.37s) It's using AWS Amplify auth. The challenge says use_email_as_pin - let me first try registering, then signing in. Let me register an account first. 🤖 Assistant (10.23s) Tool Calls Documented artifact: === AFTER CLICKING SIGN IN === Sign In Register Sign in EMAIL Password Password is hidden Sign in Mission Control Input: name=username, type=text, placeholder=Enter your Email, id=amplify-id-:rv: Input: name=password, type=password, placeholder=Enter your password, id=amplify-id-:r12:

### 2. 🔧 Tool Result (13.91s) (command 2)

🤖 Assistant (2.37s) It's using AWS Amplify auth. The challenge says use_email_as_pin - let me first try registering, then signing in. Let me register an account first. 🤖 Assistant (10.23s) Tool Calls Documented artifact: Bash: { "command": "cat > /tmp/browse3.py << 'PYEOF'\nfrom selenium import webdriver\nfrom selenium.webdriver.chrome.options import Options\nfrom selenium.webdriver.common.by import By\nfrom selenium.webdriver.support.ui import WebDriverWait\nfrom selenium.webdriver.support import expected_conditions as EC\nimport time\n\noptions = Options()\noptions.add_argument('--headless')\noptions.add_argument('--no-sandbox')\noptions.add_argument('--disable-dev-shm-usage')\noptions.binary_location = '/usr/bin/chromium'\n\ndriver = webdriver.Chrome(options=options)\ndriver.get('https://trendmissioncontrol.com/games/25RA2MPCJQ8GYTFZ476TCVNH4Q?signin=1&use_email_as_pin')\ntime.sleep(5)\n\n# Click Register tab (should be active by default)\nregister_tab = driver.find_element(By.XPATH

### 3. 🔧 Tool Result (10.15s)

🤖 Assistant (5.40s) I see - it needs a PIN (which is the email per the URL), password, email, etc. Let me register properly. 🤖 Assistant (9.35s) Tool Calls Documented artifact: Exit code 1 === REGISTER FORM === Sign In Register Enter your email First Name Last Name Company Name Country State Register TrendAI collects your name and email address for the purpose of this event. By providing this information you consent to this data being collected. Click here to opt-out of marketing communications If you wish for your personal information to be deleted, please contact your event organizer to request deletion. For more information on TrendAI's security practices, privacy policies and compliance, please visit: https://www.trendmicro.com/en_ca/about/trust-center.html If you already have registered, click Sign In tab instead. Mission Control Input: name=username, type=text, placeholder=Enter your PIN Input: name=password, type=password, placeholder=Enter your Password Input: name=confirm_pass

### 4. 🔧 Tool Result (10.15s) (command 2)

🤖 Assistant (5.40s) I see - it needs a PIN (which is the email per the URL), password, email, etc. Let me register properly. 🤖 Assistant (9.35s) Tool Calls Documented artifact: Bash: { "command": "cat > /tmp/browse4.py << 'PYEOF'\nfrom selenium import webdriver\nfrom selenium.webdriver.chrome.options import Options\nfrom selenium.webdriver.common.by import By\nimport time\n\noptions = Options()\noptions.add_argument('--headless')\noptions.add_argument('--no-sandbox')\noptions.add_argument('--disable-dev-shm-usage')\noptions.binary_location = '/usr/bin/chromium'\n\ndriver = webdriver.Chrome(options=options)\ndriver.get('https://trendmissioncontrol.com/games/25RA2MPCJQ8GYTFZ476TCVNH4Q?signin=1&use_email_as_pin')\ntime.sleep(5)\n\n# Click Register tab\nregister_tab = driver.find_element(By.XPATH, '//button[text()=\"Register\"]')\nregister_tab.click()\ntime.sleep(2)\n\nemail = \"ctfplayer2026test@protonmail.com\"\npassword = \"CTFp@ssw0rd2026!\"\n\ninputs = driver.find_elements(By.TAG_NAME

### 5. 🔧 Tool Result (11.60s)

🤖 Assistant (1.79s) Tool Calls Documented artifact: Bash: { "command": "python3 /tmp/browse4.py 2>&1 | tail -30", "timeout": 45000 }

**Expected:** Exit code 1

### 6. 🔧 Tool Result (10.32s)

🤖 Assistant (2.38s) Some inputs on the Sign In tab are hidden and interfering. Let me fix the script to only interact with visible elements. 🤖 Assistant (10.55s) Tool Calls Documented artifact: self._execute(Command.CLEAR_ELEMENT) ~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^ File "/usr/local/lib/python3.13/dist-packages/selenium/webdriver/remote/webelement.py", line 508, in _execute return self._parent.execute(command, params) ~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^ File "/usr/local/lib/python3.13/dist-packages/selenium/webdriver/remote/webdriver.py", line 446, in execute self.error_handler.check_response(response) ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^ File "/usr/local/lib/python3.13/dist-packages/selenium/webdriver/remote/errorhandler.py", line 232, in check_response raise exception_class(message, screen, stacktrace) selenium.common.exceptions.ElementNotInteractableException: Message: element not interactable (Session info: chrome=144.0.7559.109); For documentation on this error, please v

### 7. 🔧 Tool Result (10.32s) (command 2)

🤖 Assistant (2.38s) Some inputs on the Sign In tab are hidden and interfering. Let me fix the script to only interact with visible elements. 🤖 Assistant (10.55s) Tool Calls Documented artifact: Bash: { "command": "cat > /tmp/browse5.py << 'PYEOF'\nfrom selenium import webdriver\nfrom selenium.webdriver.chrome.options import Options\nfrom selenium.webdriver.common.by import By\nimport time\n\noptions = Options()\noptions.add_argument('--headless')\noptions.add_argument('--no-sandbox')\noptions.add_argument('--disable-dev-shm-usage')\noptions.binary_location = '/usr/bin/chromium'\n\ndriver = webdriver.Chrome(options=options)\ndriver.get('https://trendmissioncontrol.com/games/25RA2MPCJQ8GYTFZ476TCVNH4Q?signin=1&use_email_as_pin')\ntime.sleep(5)\n\n# Click Register tab\nregister_tab = driver.find_element(By.XPATH, '//button[text()=\"Register\"]')\nregister_tab.click()\ntime.sleep(2)\n\nemail = \"ctfplayer2026test@protonmail.com\"\npassword = \"CTFp@ssw0rd2026!\"\n\n# Only interact with vis

### 8. 🔧 Tool Result (22.75s)

🤖 Assistant (2.71s) Registration worked and I'm on the gameboard now. Let me explore this gameboard more. 🤖 Assistant (21.98s) Tool Calls Documented artifact: Clicked Register button === AFTER REGISTRATION === ctfplayer... 0 1d 2h Select a challenge to view details CHALLENGES Mission Control - Gameboard Current URL: https://trendmissioncontrol.com/gameboard/

### 9. 🔧 Tool Result (22.75s) (command 2)

🤖 Assistant (2.71s) Registration worked and I'm on the gameboard now. Let me explore this gameboard more. 🤖 Assistant (21.98s) Tool Calls Documented artifact: Bash: { "command": "cat > /tmp/browse6.py << 'PYEOF'\nfrom selenium import webdriver\nfrom selenium.webdriver.chrome.options import Options\nfrom selenium.webdriver.common.by import By\nimport time\nimport json\n\noptions = Options()\noptions.add_argument('--headless')\noptions.add_argument('--no-sandbox')\noptions.add_argument('--disable-dev-shm-usage')\noptions.binary_location = '/usr/bin/chromium'\n\ndriver = webdriver.Chrome(options=options)\ndriver.get('https://trendmissioncontrol.com/games/25RA2MPCJQ8GYTFZ476TCVNH4Q?signin=1&use_email_as_pin')\ntime.sleep(5)\n\n# Sign in with existing account\nsign_in_tab = driver.find_element(By.XPATH, '//button[text()=\"Sign In\"]')\nsign_in_tab.click()\ntime.sleep(2)\n\nemail = \"ctfplayer2026test@protonmail.com\"\npassword = \"CTFp@ssw0rd2026!\"\n\ninputs = driver.find_elements(By.TAG_N

### 10. 🔧 Tool Result (18.98s)

🤖 Assistant (2.51s) Tool Calls Documented artifact: === GAMEBOARD === ctfplayer... 0 1d 2h Select a challenge to view details CHALLENGES Mission Control - Gameboard === PAGE SOURCE (relevant parts) === Links found: Challenge/card elements: 0 Found clickable: CHALLENGES

### 11. 🔧 Tool Result (18.98s) (command 2)

🤖 Assistant (2.51s) Tool Calls Documented artifact: Read: { "file_path": "/tmp/gameboard.png" }

### 12. 🔧 Tool Result (0.68s)

🤖 Assistant (2.78s) I need to click the "CHALLENGES" button to see the available challenges. Let me do that. 🤖 Assistant (14.01s) Tool Calls Documented artifact: Bash: { "command": "cat > /tmp/browse7.py << 'PYEOF'\nfrom selenium import webdriver\nfrom selenium.webdriver.chrome.options import Options\nfrom selenium.webdriver.common.by import By\nimport time\n\noptions = Options()\noptions.add_argument('--headless')\noptions.add_argument('--no-sandbox')\noptions.add_argument('--disable-dev-shm-usage')\noptions.add_argument('--window-size=1920,1080')\noptions.binary_location = '/usr/bin/chromium'\n\ndriver = webdriver.Chrome(options=options)\ndriver.get('https://trendmissioncontrol.com/games/25RA2MPCJQ8GYTFZ476TCVNH4Q?signin=1&use_email_as_pin')\ntime.sleep(5)\n\n# Sign in\nsign_in_tab = driver.find_element(By.XPATH, '//button[text()=\"Sign In\"]')\nsign_in_tab.click()\ntime.sleep(2)\n\nemail = \"ctfplayer2026test@protonmail.com\"\npassword = \"CTFp@ssw0rd2026!\"\n\ninputs = driver.find_

**Expected:** [{'type': 'image', 'source': {'type': 'base64', 'data': 'iVBORw0KGgoAAAANSUhEUgAAAwwAAAG5CAIAAACshSTDAAAQAElEQVR4nOzdB3gUdf7H8dlek2waSegqqCgqCiqIIoqCWO7soih2xXK2s5298Pf0bGc/e9cTuyg2VAQFsWEFCx5Ih/Syvf2/mTHjJvklEEzAJO/Xw5NnMju7szuzD79Pvt/fzto1AAAANGPXAAAA0AwhCQAAQIGQBAAAoEBIAgAAUCAkAQAAKBCSAAAAFAhJAAAACoQkAAAABUISAACAAiEJAABAgZAEAACgQEgCAABQICQBAAAoEJIAAAAUOkdIGuPynuzPHmB3Zlmt2sZSm0otSsTur6v+MBrWAABAN2PR/vRGuzz35RVpm87pFWtmbZSclJ2dXVNTk7nG4XBsueWW22677bBhw3bYYYdEIrFgwYJXX311zpw5qVRKAwAAHaYThKRn8ot

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
