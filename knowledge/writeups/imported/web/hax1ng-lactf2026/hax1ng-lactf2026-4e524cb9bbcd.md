# Blogler Writeup - LACTF 2025

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2542F23213DAB3E5`
> Repository: hax1ng/LACTF2026
> Original path: web/blogler/README.md
> Source: https://github.com/hax1ng/LACTF2026/blob/53a87adf323c6e03326965f13b4286ea2867df82/web/blogler/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `lfi`
**Platform:** LACTF 2026
**Difficulty:** 

## Description

We're given a Flask blogging app where users can: Register/login Upload blog posts (markdown files) Edit their config via YAML The flag is at /flag on the server. Our goal is to read it.

## Concept

Looking at app.py, there's a config update feature that parses user-supplied YAML: The LFI protection looks solid: 1. No ../ allowed 2. Can't start with / 3. Resolved path must stay inside blog_path But there's something sneaky happening with display_name(): This function splits by underscore, capitalizes each part, and joins them back together.

## Objective

Reproduce the documented solution for Blogler Writeup - LACTF 2025 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Code Analysis
- Code Analysis (command 2)
- Bug 1: YAML Anchors Create Shared Objects
- Bug 1: YAML Anchors Create Shared Objects (command 2)

## Tools

python, file

## Phases

### analysis: Code Analysis

Looking at app.py, there's a config update feature that parses user-supplied YAML: The LFI protection looks solid: 1. No ../ allowed 2. Can't start with / 3. Resolved path must stay inside blog_path But there's something sneaky happening with display_name(): This function splits by underscore, capitalizes each part, and joins them back together.

```python
def validate_conf(old_cfg: dict, uploaded_conf: str) -> dict | str:
    conf = yaml.safe_load(uploaded_conf)

    # validate all blog entries
    for i, blog in enumerate(conf["blogs"]):
        file_name = blog["name"]
        file_path = (blog_path / file_name).resolve()

        # LFI protection
        if "../" in file_name or file_name.startswith("/") or not file_path.is_relative_to(blog_path):
            return "hacking attempt detected"

    # After validation, update user display name
    conf["user"]["name"] = display_name(conf["user"].get("name", old_cfg["user"]["name"]))
    return conf
```

### analysis: Code Analysis (command 2)

Looking at app.py, there's a config update feature that parses user-supplied YAML: The LFI protection looks solid: 1. No ../ allowed 2. Can't start with / 3. Resolved path must stay inside blog_path But there's something sneaky happening with display_name(): This function splits by underscore, capitalizes each part, and joins them back together.

```python
def display_name(username: str) -> str:
    return "".join(p.capitalize() for p in username.split("_"))
```

### analysis: Bug 1: YAML Anchors Create Shared Objects

YAML has a feature called "anchors" that lets you reference the same object multiple times: Here, user and blogs[0] are literally the same Python dict object. If you modify one, you modify both:

Documented artifact:
blogs:
  - &shared
    title: "My Blog"
    name: "safe.md"
user: *shared

### analysis: Bug 1: YAML Anchors Create Shared Objects (command 2)

YAML has a feature called "anchors" that lets you reference the same object multiple times: Here, user and blogs[0] are literally the same Python dict object. If you modify one, you modify both:

```python
>>> data['user']['name'] = 'EVIL'
>>> print(data['blogs'][0]['name'])
'EVIL'
```

### analysis: Bug 2: display_name() Can Create Absolute Paths

Check this out: The underscore gets split off, leaving /flag which stays unchanged after capitalize().

```python
>>> display_name("_/flag")
'/flag'
```

### analysis: Bug 3: pathlib Replaces Base Path with Absolute Paths

In Python's pathlib, if you join with an absolute path, it replaces the entire thing:

```python
>>> Path('/app/blogs') / '/flag'
Path('/flag')
```

### analysis: Putting It Together

Here's the attack: 1. Submit this YAML config: 2. Validation happens: blogs[0]["name"] is "_/flag" No ../ in it? ✓ Doesn't start with /? ✓ Resolves to /app/blogs/_/flag which is inside blog_path? ✓ All checks pass! 3. Then the sneaky part runs: display_name("_/flag") returns "/flag" This gets assigned to conf["user"]["name"] But wait... user and blogs[0] are the same object! So blogs[0]["name"] is now "/flag" too! 4. When we view the blog: We just read /flag!

Documented artifact:
blogs:
  - &shared
    title: "Flag"
    name: "_/flag"
user: *shared

**Expected:** returns "/flag" This gets assigned to conf["user"]["name"] But wait.

### analysis: Putting It Together (command 2)

Here's the attack: 1. Submit this YAML config: 2. Validation happens: blogs[0]["name"] is "_/flag" No ../ in it? ✓ Doesn't start with /? ✓ Resolves to /app/blogs/_/flag which is inside blog_path? ✓ All checks pass! 3. Then the sneaky part runs: display_name("_/flag") returns "/flag" This gets assigned to conf["user"]["name"] But wait... user and blogs[0] are the same object! So blogs[0]["name"] is now "/flag" too! 4. When we view the blog: We just read /flag!

```python
conf["user"]["name"] = display_name(conf["user"].get("name", ...))
```

**Expected:** returns "/flag" This gets assigned to conf["user"]["name"] But wait.

### analysis: Putting It Together (command 3)

Here's the attack: 1. Submit this YAML config: 2. Validation happens: blogs[0]["name"] is "_/flag" No ../ in it? ✓ Doesn't start with /? ✓ Resolves to /app/blogs/_/flag which is inside blog_path? ✓ All checks pass! 3. Then the sneaky part runs: display_name("_/flag") returns "/flag" This gets assigned to conf["user"]["name"] But wait... user and blogs[0] are the same object! So blogs[0]["name"] is now "/flag" too! 4. When we view the blog: We just read /flag!

```python
(blog_path / blog["name"]).read_text()
# becomes: Path('/app/blogs') / '/flag'
# which is: Path('/flag')
```

**Expected:** returns "/flag" This gets assigned to conf["user"]["name"] But wait.

### flag_recovery: Flag

("I'm gonna blog you" - cute pun on the attack vector!)

Documented artifact:
<REDACTED_FLAG>

## Lessons Learned

- Be careful with YAML anchors - they create shared mutable objects
- Validate data as close to the point of use as possible
- Watch out for transformations that happen after validation
- pathlib's behavior with absolute paths can be surprising

## Source

- Repository: `hax1ng/LACTF2026`
- Path: `web/blogler/README.md`
- Commit: `53a87adf323c6e03326965f13b4286ea2867df82`
- URL: https://github.com/hax1ng/LACTF2026/blob/53a87adf323c6e03326965f13b4286ea2867df82/web/blogler/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
