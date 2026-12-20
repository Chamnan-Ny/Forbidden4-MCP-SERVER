# Episode 3: Challenge 1

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-EF85933ACEC4B605`
> Repository: Dvd848/CTFs
> Original path: 2022_H4CK1NG_G00GL3/e03c01.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2022_H4CK1NG_G00GL3/e03c01.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** 2022 H 4 CK 1 NG G 00 GL 3
**Difficulty:** 

## Description

Can you hunt down the secret corporate documents? socat FILE:tty,raw,echo=0 TCP:multivision.h4ck.ctfcompetition.com:1337 Hint: Find the key, and put RFC 6749 to use

## Concept

Can you hunt down the secret corporate documents? socat FILE:tty,raw,echo=0 TCP:multivision.h4ck.ctfcompetition.com:1337 Hint: Find the key, and put RFC 6749 to use

## Objective

Reproduce the documented solution for Episode 3: Challenge 1 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Solution (command 2)
- Solution (command 3)

## Tools

socat, python, file

## Phases

### exploitation: Solution

Let's connect to the server: What's the password? It appears in Episode 3 of the video series: Using the password, we log into a new system: We get three files, two of them are important for this challenge (one is related to a different challenge): backup.py: todo.txt: So, the challenge is to use the API to read a file from Google Drive. Specifically, we need to implement some kind of get_token logic. We need credentials for that, let's continue exploring the server: What do we have here? These

```bash
┌──(user@kali)-[/media/sf_CTFs/h4ck1ng.google/EP003/Challenge_01]
└─$ socat FILE:`tty`,raw,echo=0 TCP:multivision.h4ck.ctfcompetition.com:1337
== proof-of-work: disabled ==
Password:
```

**Expected:** """
[WIP]
Regularly backup sensitive Google Drive files to disk
"""

import json
import requests
from time import sleep

doc_id = "1Z7CQDJhCj1G5ehvM3zB3FyxsCfdvierd1fs0UBlzFFM"

def get_file(token, file_id):
    resp = requests.get(
        f'https://docs.googleapis.com/v1/documents/{file_id}',
        headers={'Authorization': f'Bearer {token}'},
    )
    file_content = ""
    if resp.status_code != 200:
        print(f"Yikes!\n{resp.text}")
    else:
        file_content = json.loads(resp.text)['body']
    return file_content

def get_token():
    # TODO: I know it'll work with a 'documents.readonly' scope...
    # ...just need to get the access token
    pass

# Backup file every hour
while True:
    with open('backup.txt', 'a') as f:
        f.write(get_file(get_token(), doc_id))
    sleep(3600)
...
Today
[x] Added backup-tool@project-multivision.iam.gserviceaccount.com with viewer-access to super sensitive design doc
[x] Tried activating service account with gcloud, but didn't give me a documents.readonly scope
[x] Cleaned up service account key from disk before signing off

Tomorrow
[] Finish writing Google Drive backup script
...
developer@googlequanta.com:/home/developer$

### exploitation: Solution (command 2)

Let's connect to the server: What's the password? It appears in Episode 3 of the video series: Using the password, we log into a new system: We get three files, two of them are important for this challenge (one is related to a different challenge): backup.py: todo.txt: So, the challenge is to use the API to read a file from Google Drive. Specifically, we need to implement some kind of get_token logic. We need credentials for that, let's continue exploring the server: What do we have here? These

```bash
== proof-of-work: disabled ==
Password:
<REDACTED_SECRET>
*** Congratulations! ***
developer@googlequanta.com:/home/developer$ ls
backup.py  login.sh  todo.txt
developer@googlequanta.com:/home/developer$
```

**Expected:** """
[WIP]
Regularly backup sensitive Google Drive files to disk
"""

import json
import requests
from time import sleep

doc_id = "1Z7CQDJhCj1G5ehvM3zB3FyxsCfdvierd1fs0UBlzFFM"

def get_file(token, file_id):
    resp = requests.get(
        f'https://docs.googleapis.com/v1/documents/{file_id}',
        headers={'Authorization': f'Bearer {token}'},
    )
    file_content = ""
    if resp.status_code != 200:
        print(f"Yikes!\n{resp.text}")
    else:
        file_content = json.loads(resp.text)['body']
    return file_content

def get_token():
    # TODO: I know it'll work with a 'documents.readonly' scope...
    # ...just need to get the access token
    pass

# Backup file every hour
while True:
    with open('backup.txt', 'a') as f:
        f.write(get_file(get_token(), doc_id))
    sleep(3600)
...
Today
[x] Added backup-tool@project-multivision.iam.gserviceaccount.com with viewer-access to super sensitive design doc
[x] Tried activating service account with gcloud, but didn't give me a documents.readonly scope
[x] Cleaned up service account key from disk before signing off

Tomorrow
[] Finish writing Google Drive backup script
...
developer@googlequanta.com:/home/developer$

### exploitation: Solution (command 3)

Let's connect to the server: What's the password? It appears in Episode 3 of the video series: Using the password, we log into a new system: We get three files, two of them are important for this challenge (one is related to a different challenge): backup.py: todo.txt: So, the challenge is to use the API to read a file from Google Drive. Specifically, we need to implement some kind of get_token logic. We need credentials for that, let's continue exploring the server: What do we have here? These

```bash
cat .config/gcloud/legacy_credentials/backup-tool@project-multivision.iam.gserviceaccount.com/adc.json
{
  "client_email": "backup-tool@project-multivision.iam.gserviceaccount.com",
  "client_id": "105494657484877589161",
  "private_key": "<REDACTED_PRIVATE_KEY>\n",
  "private_key_id": "722d66d6da8d6d5356d73d04d9366a76c7ada494",
  "token_uri": "https://oauth2.googleapis.com/token",
  "type": "service_account"
}
```

**Expected:** """
[WIP]
Regularly backup sensitive Google Drive files to disk
"""

import json
import requests
from time import sleep

doc_id = "1Z7CQDJhCj1G5ehvM3zB3FyxsCfdvierd1fs0UBlzFFM"

def get_file(token, file_id):
    resp = requests.get(
        f'https://docs.googleapis.com/v1/documents/{file_id}',
        headers={'Authorization': f'Bearer {token}'},
    )
    file_content = ""
    if resp.status_code != 200:
        print(f"Yikes!\n{resp.text}")
    else:
        file_content = json.loads(resp.text)['body']
    return file_content

def get_token():
    # TODO: I know it'll work with a 'documents.readonly' scope...
    # ...just need to get the access token
    pass

# Backup file every hour
while True:
    with open('backup.txt', 'a') as f:
        f.write(get_file(get_token(), doc_id))
    sleep(3600)
...
Today
[x] Added backup-tool@project-multivision.iam.gserviceaccount.com with viewer-access to super sensitive design doc
[x] Tried activating service account with gcloud, but didn't give me a documents.readonly scope
[x] Cleaned up service account key from disk before signing off

Tomorrow
[] Finish writing Google Drive backup script
...
developer@googlequanta.com:/home/developer$

## Source

- Repository: `Dvd848/CTFs`
- Path: `2022_H4CK1NG_G00GL3/e03c01.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2022_H4CK1NG_G00GL3/e03c01.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
