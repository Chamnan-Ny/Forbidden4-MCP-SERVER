# Something Handmade — Writeup

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9869B7E9C2BA2D89`
> Repository: hax1ng/uiuctf-2026-writeups
> Original path: osint/something-handmade/README.md
> Source: https://github.com/hax1ng/uiuctf-2026-writeups/blob/b3ee08da5a04db5828617505e4af432a7508dd9d/osint/something-handmade/README.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: osint

**Category:** `osint`
**Subcategory:** `username_investigation`
**Platform:** Unknown
**Difficulty:** 

## Description

Most of Belda and Bink's plans are visible to everyone. Someone involved in the handmade details knows a bit more. What is it? This was an OSINT challenge built around a public wedding website. The trick was not to find hidden pixels in a photograph or decode a wedding date. Instead, we had to work out who helped with the handmade items, then use that person's name to see the wedding information available to an invited guest.

## Concept

Reproduce the documented solution for Something Handmade — Writeup and recover the flag.

## Objective

Reproduce the documented solution for Something Handmade — Writeup and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 2/2 snippets parsed; none executed.

## Indicators

- Step 3: Think about what is not public
- Step 4: Look at the data behind the RSVP page
- Step 4: Look at the data behind the RSVP page (command 2)
- Step 5: Check Carl's private event details

## Tools

python

## Phases

### analysis: Step 3: Think about what is not public

The first sentence of the prompt was also important: Most of Belda and Bink's plans are visible to everyone. That implies some plans are visible only to certain people. A wedding website has a very natural place for that: the RSVP page. Different guests can be invited to different events, so Zola needs to return guest-specific event information after someone looks up their invitation. I tried the three helper names in the RSVP lookup. All three were real guests, but Carl was the interesting one.

**Expected:** Royal Banquet and Byrulian Bappy Hour

### analysis: Step 4: Look at the data behind the RSVP page

The normal webpage is only the front end—the part a person sees. In the background, it asks Zola's API for structured JSON data. Browser developer tools, under the Network tab, make those requests visible. The wedding's account UUID was present in the page's Next.js data under wedding_account_uuid: The RSVP flow used two requests: 1. Search for a guest name and receive matching guest groups. 2. Request the full details for the selected guest group. The relevant endpoint patterns were: Carl's sea

```python
import json
import requests

BASE = "https://www.zola.com"
SLUG = "beldaandbink"
WEDDING = "98298caa-11a9-4c3e-83c2-197f59ec8235"

s = requests.Session()
ua = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/127 Safari/537.36"

# Visit the public page first so Zola gives us its usual cookies.
s.get(f"{BASE}/wedding/{SLUG}", headers={"User-Agent": ua})
csrf = s.cookies.get("CSRF-TOKEN")

headers = {
    "User-Agent": ua,
    "Accept": "application/json, text/plain, */*",
    "Content-Type": "application/json",
    "x-csrf-token": csrf,
    "Origin": BASE,
    "Referer": f"{BASE}/wedding/{SLUG}/rsvp",
}

search_url = (
    f"{BASE}/web-api/v1/publicwedding/rsvp/guest/"
    f"wedding-account/uuid/{WEDDING}/search-groups"
)

for name in ["Carl", "Nolan", "Tessa"]:
    result = s.post(search_url, headers=headers, json={"guest_name": name})
    print(f"\n--- {name} ---")
    print(json.dumps(result.json(), indent=2))
```

**Expected:** 98298caa-11a9-4c3e-83c2-197f59ec8235
...
POST /web-api/v1/publicwedding/rsvp/guest/wedding-account/uuid//search-groups

GET  /web-api/v2/publicwedding/rsvp/guest-group/uuid//wedding-account/uuid/
...
46bdaeb5-ba84-4d91-ad7b-29301af31562

### analysis: Step 4: Look at the data behind the RSVP page (command 2)

The normal webpage is only the front end—the part a person sees. In the background, it asks Zola's API for structured JSON data. Browser developer tools, under the Network tab, make those requests visible. The wedding's account UUID was present in the page's Next.js data under wedding_account_uuid: The RSVP flow used two requests: 1. Search for a guest name and receive matching guest groups. 2. Request the full details for the selected guest group. The relevant endpoint patterns were: Carl's sea

```python
CARL_GROUP = "46bdaeb5-ba84-4d91-ad7b-29301af31562"

details_url = (
    f"{BASE}/web-api/v2/publicwedding/rsvp/guest-group/uuid/{CARL_GROUP}/"
    f"wedding-account/uuid/{WEDDING}"
)

details = s.get(details_url, headers=headers).json()
print(json.dumps(details, indent=2))
```

**Expected:** 98298caa-11a9-4c3e-83c2-197f59ec8235
...
POST /web-api/v1/publicwedding/rsvp/guest/wedding-account/uuid//search-groups

GET  /web-api/v2/publicwedding/rsvp/guest-group/uuid//wedding-account/uuid/
...
46bdaeb5-ba84-4d91-ad7b-29301af31562

### analysis: Step 5: Check Carl's private event details

Carl's JSON response listed all the events attached to his invitation. The extra banquet had three meal_options: The first "meal" was obviously not food—it was the flag.

Documented artifact:
"meal_options": [
  {
    "name": "<REDACTED_FLAG>"
  },
  {
    "name": "chicken"
  },
  {
    "name": "fish"
  }
]

### flag_recovery: Flag

Perform the documented Flag step.

**Expected:** <REDACTED_FLAG>

## Source

- Repository: `hax1ng/uiuctf-2026-writeups`
- Path: `osint/something-handmade/README.md`
- Commit: `b3ee08da5a04db5828617505e4af432a7508dd9d`
- URL: https://github.com/hax1ng/uiuctf-2026-writeups/blob/b3ee08da5a04db5828617505e4af432a7508dd9d/osint/something-handmade/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
