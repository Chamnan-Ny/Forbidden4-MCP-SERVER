# Most Cookies

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-95B7D87AF50DD061`
> Repository: apoirrier/CTFs-writeups
> Original path: PicoCTF/Web/MostCookies.md
> Source: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/PicoCTF/Web/MostCookies.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** picoCTF
**Difficulty:** 

## Description

By going to the webpage, we see that we can enter some value. This changes the session cookie, and if we enter the proposed choice snickerdoodle, we get a page saying Hello snickerdoodle, but stating this is a regular cookie. By inputting the cookie on CyberChef, I see this is the base64 encoding of {"very_auth": "snickerdoodle"} along with some sort of signature on it. By reading the source code, I see that I can get the flag if I manage to get the value of very_auth to admin. However the signature prevents me from doing it directly. Thankfully, I see the line on the server code app.secret_key = random.choice(cookie_names), which means the signature is performed using one of those private keys. As it only has roughly 30 different values, I can bruteforce the key value easily.

## Concept

Reproduce the documented solution for Most Cookies and recover the flag.

## Objective

Reproduce the documented solution for Most Cookies and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 2/2 snippets parsed; none executed.

## Indicators

- Solution
- Solution (command 2)

## Tools

python, file, cyberchef

## Phases

### exploitation: Solution

I have used flask-unsign to brute force the key and sign my new cookie. First to brute force the key, I extract each possible value in a text file named keys.txt. Then I run this command: with the value of the cookie I have found by inputting snickerdoodle. This tells me the key is peanut butter. Then I craft my own cookie: I input the value on the website and I get back the flag. Flag:

```bash
flask-unsign -u -c eyJ2ZXJ5X2F1dGgiOiJzbmlja2VyZG9vZGxlIn0.YV8OLw.dIhVhH8cI6zLjzpW5GDWAIKoipM -w keys.txt
```

### exploitation: Solution (command 2)

I have used flask-unsign to brute force the key and sign my new cookie. First to brute force the key, I extract each possible value in a text file named keys.txt. Then I run this command: with the value of the cookie I have found by inputting snickerdoodle. This tells me the key is peanut butter. Then I craft my own cookie: I input the value on the website and I get back the flag. Flag:

```bash
flask-unsign --sign --cookie "{'very_auth': 'admin'}" --
secret 'peanut butter'
```

## Source

- Repository: `apoirrier/CTFs-writeups`
- Path: `PicoCTF/Web/MostCookies.md`
- Commit: `ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc`
- URL: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/PicoCTF/Web/MostCookies.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
