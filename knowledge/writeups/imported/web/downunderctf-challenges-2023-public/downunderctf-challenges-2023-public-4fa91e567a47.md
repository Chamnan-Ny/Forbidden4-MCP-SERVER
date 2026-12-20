# crossedmonkes

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6A529D8D45DED30B`
> Repository: downunderctf/Challenges_2023_Public
> Original path: web/crossedmonkes/README.md
> Source: https://github.com/downunderctf/Challenges_2023_Public/blob/b48f83db2984bc7fa2ec7879a32d7efb1be8d333/web/crossedmonkes/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `xss`
**Platform:** Challenges 2023 Public
**Difficulty:** 

## Description

crossed monkes ============ Category: web Difficulty: hard Author: ghostccamm Files: crossedmonkes.zip Ports Open: 1337, 3000 Ghostccamm gave 24 monkes 4,200 cans of energy drinks and locked them in a basement to develop a *secure file sharing platform*. After 3 days with no sleep, the monkes built this website. However, they are very cross for some reason. To access the bot add -bot at the end of your challenge instance domain. Important! When exploiting the challenge instance, use your instance hostname not http://monkestorage:3000! Author: ghostccamm

## Concept

crossed monkes ============ Category: web Difficulty: hard Author: ghostccamm Files: crossedmonkes.zip Ports Open: 1337, 3000 Ghostccamm gave 24 monkes 4,200 cans of energy drinks and locked them in a basement to develop a *secure file sharing platform*. After 3 days with no sleep, the monkes built this website. However, they are very cross for some reason. To access the bot add -bot at the end of your challenge instance domain. Important! When exploiting the challenge instance, use your instance hostname not http://monkestorage:3000! Author: ghostccamm

## Objective

Reproduce the documented solution for crossedmonkes and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

file

## Phases

### exploitation: Solution

The goal is to achieve XSS on the website and retrieve the flag from /flag on the monkestorage site. The first issue is that there are no CSRF security mechanisms. Therefore, you can trick a monke to upload a file by exploiting this CSRF vulnerability. The second issue is that SVG files can be uploaded, that allow executing JavaScript. However, the SVG uploads are *sanitised* by being converted to a PNG file. Below is the code for parsing the SVG file. The issue here is that the SVG is saved to

```py
def convert_svg2png(filename: str):
    new_filename = os.path.splitext(filename)[0] + ".png"
    file_path = safe_join(STORAGE_PATH, filename)
    new_path = safe_join(STORAGE_PATH, new_filename)
    try:
        svg2png(
            url=file_path, write_to=new_path,
            parent_height=1024, parent_width=1024
        )
    finally:
        os.remove(file_path)
    return new_filename
```

## Source

- Repository: `downunderctf/Challenges_2023_Public`
- Path: `web/crossedmonkes/README.md`
- Commit: `b48f83db2984bc7fa2ec7879a32d7efb1be8d333`
- URL: https://github.com/downunderctf/Challenges_2023_Public/blob/b48f83db2984bc7fa2ec7879a32d7efb1be8d333/web/crossedmonkes/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
