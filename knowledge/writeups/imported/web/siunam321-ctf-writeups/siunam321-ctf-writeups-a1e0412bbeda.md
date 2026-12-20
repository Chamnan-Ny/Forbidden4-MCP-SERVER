# Simple Login

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-753B80804D5DAE51`
> Repository: siunam321/CTF-Writeups
> Original path: AlpacaHack-Round-2-Web/Simple-Login/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/AlpacaHack-Round-2-Web/Simple-Login/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `sql_injection`
**Platform:** Unknown
**Difficulty:** 

## Description

84 solves / 108 points Author: @ark Overall difficulty for me (From 1-10 stars): ★★☆☆☆☆☆☆☆☆

## Concept

84 solves / 108 points Author: @ark Overall difficulty for me (From 1-10 stars): ★★☆☆☆☆☆☆☆☆

## Objective

Reproduce the documented solution for Simple Login and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Enumeration
- Exploitation
- Exploitation (command 2)
- Exploitation (command 3)

## Tools

burpsuite, python, file

## Phases

### enumeration: Enumeration

Index page: When we go to /, it redirected us to /login, which means we'll need to login first. Let's try some random credentials, such as admin:admin: Burp Suite HTTP history: When we clicked the "Login" button, it'll send a POST request to /login with parameter username and password. As expected, since the random credential that we just submitted is incorrect, it responded to us with "No user". Hmm... Because this kind of request usually done with a database. Let's try some SQL injection paylo

```bash
┌[siunam♥Mercury]-(~/ctf/AlpacaHack-Round-2-(Web)/Simple-Login)-[2024.09.01|17:05:36(HKT)]
└> file simple-login.tar.gz
simple-login.tar.gz: gzip compressed data, from Unix, original size modulo 2^32 20480
┌[siunam♥Mercury]-(~/ctf/AlpacaHack-Round-2-(Web)/Simple-Login)-[2024.09.01|17:05:38(HKT)]
└> tar xvzf simple-login.tar.gz
simple-login/
simple-login/db/
simple-login/db/init.sql
simple-login/compose.yaml
simple-login/web/
simple-login/web/app.py
simple-login/web/templates/
simple-login/web/templates/index.html
simple-login/web/templates/login.html
simple-login/web/Dockerfile
simple-login/web/requirements.txt
```

**Expected:** USE chall;

DROP TABLE IF EXISTS flag;
CREATE TABLE IF NOT EXISTS flag (
    value VARCHAR(128) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_bin;

-- On the remote server, a real flag is inserted.
INSERT INTO flag (value) VALUES ('<REDACTED_FLAG>');
[...]
...
@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username")
        password = <REDACTED_SECRET>"password")

        if username is None or password is None:
            return "Missing required parameters", 400
        if len(username) > 64 or len(password) > 64:
            return "Too long parameters", 400
        if "'" in username or "'" in password:
            <REDACTED_SECRET> "Do not try SQL injection 🤗", 400

        conn = None
        try:
            conn = db()
            with conn.cursor() as cursor:
                cursor.execute(
                    f"SELECT * FROM users WHERE username = '{username}' AND password = <REDACTED_SECRET>'"
                )
                user = cursor.fetchone()
        [...]
    else:
        [...]
...
@app.route("/login", methods=["GET", "POST"])
def login():
    [...]
    if "'

### exploitation: Exploitation

Can we bypass this filter? Well, yes! To do so, we can use a backslash character (\) in the username parameter to escape the string, and then we can inject our SQL injection payload into the password parameter! Original SQL query: Our payload: Nice! Let's test this! We now successfully bypassed the authenticated via SQL injection! But wait, the flag is in the table flag... To exfiltrate the flag record, we can use an error-based SQL injection payload, such as the following: Note: The above paylo

Documented artifact:
SELECT * FROM users WHERE username = '{username}' AND password = <REDACTED_SECRET>'

### exploitation: Exploitation (command 2)

Can we bypass this filter? Well, yes! To do so, we can use a backslash character (\) in the username parameter to escape the string, and then we can inject our SQL injection payload into the password parameter! Original SQL query: Our payload: Nice! Let's test this! We now successfully bypassed the authenticated via SQL injection! But wait, the flag is in the table flag... To exfiltrate the flag record, we can use an error-based SQL injection payload, such as the following: Note: The above paylo

Documented artifact:
SELECT * FROM users WHERE username = '\' AND password = ' OR 1=1-- -'

### exploitation: Exploitation (command 3)

Can we bypass this filter? Well, yes! To do so, we can use a backslash character (\) in the username parameter to escape the string, and then we can inject our SQL injection payload into the password parameter! Original SQL query: Our payload: Nice! Let's test this! We now successfully bypassed the authenticated via SQL injection! But wait, the flag is in the table flag... To exfiltrate the flag record, we can use an error-based SQL injection payload, such as the following: Note: The above paylo

Documented artifact:
POST /login HTTP/1.1
Host: {target_ip}:41670
Content-Type: application/x-www-form-urlencoded
Content-Length: 33

username=\&password=<REDACTED_SECRET>

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `AlpacaHack-Round-2-Web/Simple-Login/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/AlpacaHack-Round-2-Web/Simple-Login/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
