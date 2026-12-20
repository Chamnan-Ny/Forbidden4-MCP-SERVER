# 247ctf

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-57EAD0D65B2AD27C`
> Repository: jesusgavancho/obsidian
> Original path: labs/web/247ctf.md
> Source: https://github.com/jesusgavancho/obsidian/blob/74b027cff8d3e1b8cc448ba8fbb89b87b24f6dfc/labs/web/247ctf.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Source We need to go to the /flag endpoint and look into the cookies. After base64 decoding twice, we get the flag.

## Concept

Source We need to go to the /flag endpoint and look into the cookies. After base64 decoding twice, we get the flag.

## Objective

Reproduce the documented solution for 247ctf and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- SECURED SESSION
- TRUSTED CLIENT
- COMPARE THE PAIR
- COMPARE THE PAIR (command 2)

## Tools

python

## Phases

### analysis: SECURED SESSION

Source We need to go to the /flag endpoint and look into the cookies. After base64 decoding twice, we get the flag.

```python
-snip-
@app.route("/flag")
def index():
    secret_key = secret_key_to_int(request.args['secret_key']) if 'secret_key' in request.args else None
    session['flag'] = flag
    if secret_key == app.config['SECRET_KEY']:
      return session['flag']
    else:
      return "Incorrect secret key!"
-snip-
```

**Expected:** eyJmbGFnIjp7IiBiIjoiTWpRM1ExUkdlMlJoT0RBM09UVm1PR0UxWTJGaU1tVXdNemRrTnpNNE5UZ3dOMkk1WVRreGZRPT0ifX0
{"flag":{" b":"MjQ3Q1RGe2RhODA3OTVmOGE1Y2FiMmUwMzdkNzM4NTgwN2I5YTkxfQ=="}}
<REDACTED_FLAG>

### analysis: TRUSTED CLIENT

Looking into the source we find some jsfuck code which we can decode to standard javascript using any given online tool.

Documented artifact:
if (this.username.value == 'the_flag_is' && this.password.value == '<REDACTED_FLAG>'){ alert('Valid username and password!'); } else { alert('Invalid username and password!'); }

### analysis: COMPARE THE PAIR

Source This code contains a typical PHP magic hash vulnerability. Using the script below, I compute a number that when appended to the salt, passes the flag condition. After running the script for a while, we finally get the hash. Putting the number as the get parameter "password": 247ctf.com/?password=<REDACTED_SECRET> Flag: <REDACTED_FLAG>

### analysis: COMPARE THE PAIR (command 2)

Source This code contains a typical PHP magic hash vulnerability. Using the script below, I compute a number that when appended to the salt, passes the flag condition. After running the script for a while, we finally get the hash. Putting the number as the get parameter "password": 247ctf.com/?password=<REDACTED_SECRET> Flag: <REDACTED_FLAG>

```python
import itertools
from hashlib import md5
import string

salt = 'f789bbc328a3d1a3'

flag = False

for i in itertools.count():
    to_hash = salt + str(i)
    then_hash = md5(to_hash.encode()).hexdigest()
    print(f'{to_hash} -> {then_hash}')
    if then_hash[:2] == '0e' and then_hash[2:].isnumeric():
        input()
```

### analysis: COMPARE THE PAIR (command 3)

Source This code contains a typical PHP magic hash vulnerability. Using the script below, I compute a number that when appended to the salt, passes the flag condition. After running the script for a while, we finally get the hash. Putting the number as the get parameter "password": 247ctf.com/?password=<REDACTED_SECRET> Flag: <REDACTED_FLAG>

Documented artifact:
# ...
# f789bbc328a3d1a3237701816 -> eac5caf7ed7c39299c49840754f882d4
# f789bbc328a3d1a3237701817 -> 4f743cac51ce63a5d51aab8cedf9a7ba
# f789bbc328a3d1a3237701818 -> 0e668271403484922599527929534016

## Source

- Repository: `jesusgavancho/obsidian`
- Path: `labs/web/247ctf.md`
- Commit: `74b027cff8d3e1b8cc448ba8fbb89b87b24f6dfc`
- URL: https://github.com/jesusgavancho/obsidian/blob/74b027cff8d3e1b8cc448ba8fbb89b87b24f6dfc/labs/web/247ctf.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
