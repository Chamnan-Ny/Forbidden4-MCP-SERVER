# scanner service

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-DC20A570812021F2`
> Repository: project-sekai-ctf/sekaictf-2023
> Original path: web/scanner-service/solution/README.md
> Source: https://github.com/project-sekai-ctf/sekaictf-2023/blob/4dc0f1fb2836c64b3a502e2538ba32530996b8c9/web/scanner-service/solution/README.md
> License: GPL
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Sekaictf 2023
**Difficulty:** 

## Description

Inspecting the source code, we find that the app provides options to scan a user specified host port pair using nmap, and passes the user input to the shell. However, there are some protections in place, which validate both the host and port. They are all located in the helper module. Let's examine first valid_port: It first checks whether the given value is defined and then converts it to an integer in order to check whether it lies in a valid port range. Checking the documentation, we notice that to_i will try to interpret the leading characters as an int, even if the characters following are not decimals: This allows to bypass the checks for a valid port. Lets continue with valid_ip, whic

## Concept

Inspecting the source code, we find that the app provides options to scan a user specified host port pair using nmap, and passes the user input to the shell. However, there are some protections in place, which validate both the host and port. They are all located in the helper module. Let's examine first valid_port: It first checks whether the given value is defined and then converts it to an integer in order to check whether it lies in a valid port range. Checking the documentation, we notice that to_i will try to interpret the leading characters as an int, even if the characters following are not decimals: This allows to bypass the checks for a valid port. Lets continue with valid_ip, whic

## Objective

Reproduce the documented solution for scanner service and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Sekai Web-Scanner Writeup
- Sekai Web-Scanner Writeup (command 2)
- Sekai Web-Scanner Writeup (command 3)

## Tools

nmap, wget, python

## Phases

### recon: Sekai Web-Scanner Writeup

Inspecting the source code, we find that the app provides options to scan a user specified host port pair using nmap, and passes the user input to the shell. However, there are some protections in place, which validate both the host and port. They are all located in the helper module. Let's examine first valid_port: It first checks whether the given value is defined and then converts it to an integer in order to check whether it lies in a valid port range. Checking the documentation, we notice t

```ruby
def valid_port?(input)
  !input.nil? and (1..65535).cover?(input.to_i)
end
```

### recon: Sekai Web-Scanner Writeup (command 2)

Inspecting the source code, we find that the app provides options to scan a user specified host port pair using nmap, and passes the user input to the shell. However, there are some protections in place, which validate both the host and port. They are all located in the helper module. Let's examine first valid_port: It first checks whether the given value is defined and then converts it to an integer in order to check whether it lies in a valid port range. Checking the documentation, we notice t

```ruby
"99 red balloons".to_i   #=> 99
```

### recon: Sekai Web-Scanner Writeup (command 3)

Inspecting the source code, we find that the app provides options to scan a user specified host port pair using nmap, and passes the user input to the shell. However, there are some protections in place, which validate both the host and port. They are all located in the helper module. Let's examine first valid_port: It first checks whether the given value is defined and then converts it to an integer in order to check whether it lies in a valid port range. Checking the documentation, we notice t

```ruby
def valid_ip?(input)
  pattern = /\A((25[0-5]|2[0-4]\d|[01]?\d{1,2})\.){3}(25[0-5]|2[0-4]\d|[01]?\d{1,2})\z/
  !input.nil? and !!(input =~ pattern)
end
```

## Source

- Repository: `project-sekai-ctf/sekaictf-2023`
- Path: `web/scanner-service/solution/README.md`
- Commit: `4dc0f1fb2836c64b3a502e2538ba32530996b8c9`
- URL: https://github.com/project-sekai-ctf/sekaictf-2023/blob/4dc0f1fb2836c64b3a502e2538ba32530996b8c9/web/scanner-service/solution/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
