# url checker

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B04A1E5AA0DCD9DB`
> Repository: SECCON/SECCON_Beginners_CTF_2025
> Original path: misc/url-checker/writeup.md
> Source: https://github.com/SECCON/SECCON_Beginners_CTF_2025/blob/4634eb65935a085def1c88abab2c67752d5fe822/misc/url-checker/writeup.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** SECCON Beginners CTF 2025
**Difficulty:** 

## Description

Public seccon beginners ctf 2025 write-up for url checker2.

## Concept

Public seccon beginners ctf 2025 write-up for url checker2.

## Objective

Reproduce the documented solution for url checker2 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

netcat

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```py
allowed_hostname = "example.com"
user_input = input("Enter a URL: ").strip()
parsed = urlparse(user_input)

try:
    if parsed.hostname == allowed_hostname:
        print("You entered the allowed URL :)")
    elif parsed.hostname and parsed.hostname.startswith(allowed_hostname):
        print(f"Valid URL :)")
        print("Flag: <REDACTED_FLAG>")
    else:
        print(f"Invalid URL x_x, expected hostname {allowed_hostname}, got {parsed.hostname if parsed.hostname else 'None'}")
except Exception as e:
    print("Error happened")
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```py
user_input = input("Enter a URL: ").strip()
parsed = urlparse(user_input)
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```py
allowed_hostname = "example.com"
...
if parsed.hostname == allowed_hostname:
    print("You entered the allowed URL :)")
elif parsed.hostname and parsed.hostname.startswith(allowed_hostname):
    print(f"Valid URL :)")
    print("Flag: <REDACTED_FLAG>")
```

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

```bash
nc localhost 33457

 _   _ ____  _        ____ _               _
| | | |  _ \| |      / ___| |__   ___  ___| | _____ _ __
| | | | |_) | |     | |   | '_ \ / _ \/ __| |/ / _ \ '__|
| |_| |  _ > Enter a URL: //example.com.attacker.com
Valid URL :)
Flag: <REDACTED_FLAG>
```

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```py
allowed_hostname = "example.com"
user_input = input("Enter a URL: ").strip()
parsed = urlparse(user_input)

# Remove port if present
input_hostname = None
if ':' in parsed.netloc:
    input_hostname = parsed.netloc.split(':')[0]

try:
    if parsed.hostname == allowed_hostname:
        print("You entered the allowed URL :)")
    elif input_hostname and input_hostname == allowed_hostname and parsed.hostname and parsed.hostname.startswith(allowed_hostname):
        print(f"Valid URL :)")
        print("Flag: <REDACTED_FLAG>")
    else:
        print(f"Invalid URL x_x, expected hostname {allowed_hostname}, got {parsed.hostname if parsed.hostname else 'None'}")
except Exception as e:
    print("Error happened")
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```py
# Remove port if present
input_hostname = None
if ':' in parsed.netloc:
    input_hostname = parsed.netloc.split(':')[0]
```

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

```py
allowed_hostname = "example.com"
...
if parsed.hostname == allowed_hostname:
    print("You entered the allowed URL :)")
elif input_hostname and input_hostname == allowed_hostname and parsed.hostname and parsed.hostname.startswith(allowed_hostname):
    print(f"Valid URL :)")
    print("Flag: <REDACTED_FLAG>")
```

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

```bash
nc localhost 33458

 _   _ ____  _        ____ _               _
| | | |  _ \| |      / ___| |__   ___  ___| | _____ _ __
| | | | |_) | |     | |   | '_ \ / _ \/ __| |/ / _ \ '__|
| |_| |  _ > Enter a URL: //example.com:pass@example.com.attacker.com
Valid URL :)
Flag: <REDACTED_FLAG>
```

## Source

- Repository: `SECCON/SECCON_Beginners_CTF_2025`
- Path: `misc/url-checker/writeup.md`
- Commit: `4634eb65935a085def1c88abab2c67752d5fe822`
- URL: https://github.com/SECCON/SECCON_Beginners_CTF_2025/blob/4634eb65935a085def1c88abab2c67752d5fe822/misc/url-checker/writeup.md
- Source: https://github.com/SECCON/SECCON_Beginners_CTF_2025/blob/4634eb65935a085def1c88abab2c67752d5fe822/misc/url-checker2/writeup.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
