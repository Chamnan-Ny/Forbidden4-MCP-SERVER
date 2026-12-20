# LA CTF 2026: web/blogler

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-83CB71D23A7BB2E1`
> Repository: CUCTF/ctf-writeups
> Original path: lactf-2026/web/blogler/blogler-writeup.md
> Source: https://github.com/CUCTF/ctf-writeups/blob/735ab9bae56924b6ef14323a8f57b96076d0c19c/lactf-2026/web/blogler/blogler-writeup.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `lfi`
**Platform:** Lactf 2026
**Difficulty:** 

## Description

Blogler is a blogging platform built in Flask where users register an account and write blog posts in Markdown. Users are also able to modify YAML configuration. The code has built-in checks for ../ and /(root) directory traversal in the YAML configuration. The goal of the challenge is to find the flag in a flag file on the server.

## Concept

The website is built with Flask, which defines routes that map URLs to specific view functions. In app.py, each GET request is defined using decorators. For example, @app.get("/blog/") defines a dynamic route that retrieves the blog posts for a specific username. By manipulating the username of the user, you are able to traverse different routes. For example, changing the username to ../login causes clicking the blog to redirect to the login page, and ../config causes clicking the blog to redirect to the config page. Since this allows us to traverse, we can use this to find /flag in the server.

## Objective

Reproduce the documented solution for LA CTF 2026: web/blogler and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Exploitation
- Exploitation (command 2)
- Exploitation (command 3)

## Tools

python, file

## Phases

### exploitation: Exploitation

Although such traversal can result in different routes, there is no /flag decorator defined so we cannot directly reach the flag. There are a couple of other things to notice in order to make this work. First, the display_name function used to remove underscores and make usernames more readable or user friendly. Second, YAML supports anchors (&) and aliases (*), which creates references to the same object specified. Using these points, we can craft a method to dump the flag file to the screen. O

Documented artifact:
blogs:
  - &ref
    name: "hi_blog_4b7f6c44a31806e7.md"
    title: "hi"
user: *ref

### exploitation: Exploitation (command 2)

Although such traversal can result in different routes, there is no /flag decorator defined so we cannot directly reach the flag. There are a couple of other things to notice in order to make this work. First, the display_name function used to remove underscores and make usernames more readable or user friendly. Second, YAML supports anchors (&) and aliases (*), which creates references to the same object specified. Using these points, we can craft a method to dump the flag file to the screen. O

Documented artifact:
blogs:
  - &ref
    name: "._._/._._/flag"
    title: "flag"
user: *ref

### exploitation: Exploitation (command 3)

Although such traversal can result in different routes, there is no /flag decorator defined so we cannot directly reach the flag. There are a couple of other things to notice in order to make this work. First, the display_name function used to remove underscores and make usernames more readable or user friendly. Second, YAML supports anchors (&) and aliases (*), which creates references to the same object specified. Using these points, we can craft a method to dump the flag file to the screen. O

Documented artifact:
blogs:
- &id001
  name: ../../flag
  password: hi
  title: Blog Title
user: *id001

## Source

- Repository: `CUCTF/ctf-writeups`
- Path: `lactf-2026/web/blogler/blogler-writeup.md`
- Commit: `735ab9bae56924b6ef14323a8f57b96076d0c19c`
- URL: https://github.com/CUCTF/ctf-writeups/blob/735ab9bae56924b6ef14323a8f57b96076d0c19c/lactf-2026/web/blogler/blogler-writeup.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
