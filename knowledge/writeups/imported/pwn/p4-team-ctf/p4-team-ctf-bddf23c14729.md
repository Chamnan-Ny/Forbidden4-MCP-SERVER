# pwn worst

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4994F31F40E136A2`
> Repository: p4-team/ctf
> Original path: 2016-06-04-backdoor-ctf/pwn_worst/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2016-06-04-backdoor-ctf/pwn_worst/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `general`
**Platform:** 2016 06 04 Backdoor CTF
**Difficulty:** 

## Description

ENG PL We get netcat connection parameters to work with. After connecting to the server we get a custom command-line prompt, but typing some random things cause the connection to close. Some fuzzing lead us to typing 1+() which crashes with a nice python exception that we can't add int to a tuple. This means that our input has to be evaluated by python interpreter. We use this to run: To get a real shell on the target machine. After that we tried the standard aproach with find flag but it gave us nothing. Fortunately we came back to task description which stated that the admin is environmentalist and so we typed set to see evn variables and there was a variable named _F_L_AG containing the f

## Concept

ENG PL We get netcat connection parameters to work with. After connecting to the server we get a custom command-line prompt, but typing some random things cause the connection to close. Some fuzzing lead us to typing 1+() which crashes with a nice python exception that we can't add int to a tuple. This means that our input has to be evaluated by python interpreter. We use this to run: To get a real shell on the target machine. After that we tried the standard aproach with find flag but it gave us nothing. Fortunately we came back to task description which stated that the admin is environmentalist and so we typed set to see evn variables and there was a variable named _F_L_AG containing the f

## Objective

Reproduce the documented solution for pwn worst and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Worst Pwn Ever (Pwn)
- Worst Pwn Ever (Pwn) (command 2)

## Tools

netcat, python

## Phases

### analysis: Worst Pwn Ever (Pwn)

ENG PL We get netcat connection parameters to work with. After connecting to the server we get a custom command-line prompt, but typing some random things cause the connection to close. Some fuzzing lead us to typing 1+() which crashes with a nice python exception that we can't add int to a tuple. This means that our input has to be evaluated by python interpreter. We use this to run: To get a real shell on the target machine. After that we tried the standard aproach with find flag but it gave u

```python
__import__("pty").spawn("/bin/sh")
```

### analysis: Worst Pwn Ever (Pwn) (command 2)

ENG PL We get netcat connection parameters to work with. After connecting to the server we get a custom command-line prompt, but typing some random things cause the connection to close. Some fuzzing lead us to typing 1+() which crashes with a nice python exception that we can't add int to a tuple. This means that our input has to be evaluated by python interpreter. We use this to run: To get a real shell on the target machine. After that we tried the standard aproach with find flag but it gave u

```python
__import__("pty").spawn("/bin/sh")
```

## Source

- Repository: `p4-team/ctf`
- Path: `2016-06-04-backdoor-ctf/pwn_worst/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2016-06-04-backdoor-ctf/pwn_worst/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
