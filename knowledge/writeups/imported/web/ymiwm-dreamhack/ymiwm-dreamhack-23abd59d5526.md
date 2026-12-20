# csrf-2

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E8C700977E1719B4`
> Repository: ymiwm/Dreamhack
> Original path: Wargame/csrf-2/WriteUp.md
> Source: https://github.com/ymiwm/Dreamhack/blob/54e1b655cf143cc3ba5aeb5b8a1887b407ea5a09/Wargame/csrf-2/WriteUp.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `csrf`
**Platform:** Unknown
**Difficulty:** 

## Description

Link (csrf-2) Environment 1. Code Analysis[1] app.py users read_url check_csrf / /vuln /flag /login /change_password 2. Vulnerability[2] CSRF(Cross Site Request Forgery) 3. Scenario[3] 4. Payload[4] 5. Exploit[5] 6. Conclusion[6]

## Concept

app.py users users = { 'guest': 'guest', 'admin': FLAG } 유저 정보를 dictionary 형태로 저장하고 있다. admin이 FLAG값을 가지고 있다. read_url def read_url(url, cookie={"name": "name", "value": "value"}): cookie.update({"domain": "127.0.0.1"}) try: service = Service(executable_path="/chromedriver") options = webdriver.ChromeOptions() for _ in [ "headless", "window-size=1920x1080", "disable-gpu", "no-sandbox", "disable-dev-shm-usage", ]: options.add_argument(_) driver = webdriver.Chrome(service=service, options=options) driver.implicitly_wait(3) driver.set_page_load_timeout(3) driver.get("http://127.0.0.1:8000/") driver.add_cookie(cookie) driver.get(url) except Exception as e: driver.quit() print(str(e)) return str(

## Objective

Reproduce the documented solution for csrf-2 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Tools

python

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** Language: Python
Framework: Flask, Selenium

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:

## Source

- Repository: `ymiwm/Dreamhack`
- Path: `Wargame/csrf-2/WriteUp.md`
- Commit: `54e1b655cf143cc3ba5aeb5b8a1887b407ea5a09`
- URL: https://github.com/ymiwm/Dreamhack/blob/54e1b655cf143cc3ba5aeb5b8a1887b407ea5a09/Wargame/csrf-2/WriteUp.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
