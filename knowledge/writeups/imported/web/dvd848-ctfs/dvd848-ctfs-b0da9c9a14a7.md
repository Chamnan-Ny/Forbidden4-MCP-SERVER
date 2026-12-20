# Welcome to my new FaaS! (Flask as a Service)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-44CF0843DC072530`
> Repository: Dvd848/CTFs
> Original path: 2019_TAMUctf/Science.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2019_TAMUctf/Science.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** 2019 TAMUctf
**Difficulty:** 

## Description

The website included a form which allowed combining two chemicals (freetext). The result was a page which pretty much included a GIF: The title mentioned Flask, and a common vulnerability for Flask sites is "template injection" - we input python code encapsulated in double curly brackets and it gets executed by the template manager. In many cases the Python runtime environment is sandboxed, so this won't work: But this will: Notice how the code was executed and was printed as the result. From here, there are several known ways to arrive to RCE. Each time we add another expression that gets us closer to some important class such as os. I created a simple prompt that will allow me to build my

## Concept

The website included a form which allowed combining two chemicals (freetext). The result was a page which pretty much included a GIF: The title mentioned Flask, and a common vulnerability for Flask sites is "template injection" - we input python code encapsulated in double curly brackets and it gets executed by the template manager. In many cases the Python runtime environment is sandboxed, so this won't work: But this will: Notice how the code was executed and was printed as the result. From here, there are several known ways to arrive to RCE. Each time we add another expression that gets us closer to some important class such as os. I created a simple prompt that will allow me to build my

## Objective

Reproduce the documented solution for Welcome to my new FaaS! (Flask as a Service) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Description:
- Solution:
- Solution: (command 2)
- Solution: (command 3)

## Tools

curl, python

## Phases

### analysis: Description:

A link to a website was attached.

Documented artifact:
#### Please enter the two chemicals you would like to combine:

### exploitation: Solution:

The website included a form which allowed combining two chemicals (freetext). The result was a page which pretty much included a GIF: The title mentioned Flask, and a common vulnerability for Flask sites is "template injection" - we input python code encapsulated in double curly brackets and it gets executed by the template manager. In many cases the Python runtime environment is sandboxed, so this won't work: But this will: Notice how the code was executed and was printed as the result. From he

```bash
root@kali:/media/sf_CTFs/tamu/Science# curl "http://web3.tamuctf.com/science" -X POST --data "chem1=a&chem2=b"

### The result of combining a and b is:
```

### exploitation: Solution: (command 2)

The website included a form which allowed combining two chemicals (freetext). The result was a page which pretty much included a GIF: The title mentioned Flask, and a common vulnerability for Flask sites is "template injection" - we input python code encapsulated in double curly brackets and it gets executed by the template manager. In many cases the Python runtime environment is sandboxed, so this won't work: But this will: Notice how the code was executed and was printed as the result. From he

```bash
root@kali:/media/sf_CTFs/tamu/Science# curl "http://web3.tamuctf.com/science" -X POST --data "chem1={{print(1)}}&chem2=b"
Something went wrong
```

### exploitation: Solution: (command 3)

The website included a form which allowed combining two chemicals (freetext). The result was a page which pretty much included a GIF: The title mentioned Flask, and a common vulnerability for Flask sites is "template injection" - we input python code encapsulated in double curly brackets and it gets executed by the template manager. In many cases the Python runtime environment is sandboxed, so this won't work: But this will: Notice how the code was executed and was printed as the result. From he

```bash
root@kali:/media/sf_CTFs/tamu/Science# curl "http://web3.tamuctf.co-data "chem1={{''.__class__}}&chem2=b"

### The result of combining  and b is:
```

## Source

- Repository: `Dvd848/CTFs`
- Path: `2019_TAMUctf/Science.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2019_TAMUctf/Science.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
