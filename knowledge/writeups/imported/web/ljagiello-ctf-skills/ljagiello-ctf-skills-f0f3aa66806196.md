# CTF Web - Server-Side Code Execution & Access Attacks - Python f-string Format Injection Blind Extraction (Meepwn CTF Quals 2018)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9536A10F252563D7`
> Repository: ljagiello/ctf-skills
> Original path: ctf-web/server-side-exec.md
> Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-web/server-side-exec.md#ruby-objectspace-memory-scanning-for-flag-extraction-tokyo-westerns-2016
> License: MIT
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Bypass via string concatenation in bracket notation: Key insight: JavaScript eval blocklists filtering keywords like require, process, or constructor are bypassed with string concatenation in bracket notation. ['con'+'structor'] accesses Function constructor, which creates functions from strings -- equivalent to eval with no keyword to block.

## Concept

Bypass via string concatenation in bracket notation: Key insight: JavaScript eval blocklists filtering keywords like require, process, or constructor are bypassed with string concatenation in bracket notation. ['con'+'structor'] accesses Function constructor, which creates functions from strings -- equivalent to eval with no keyword to block.

## Objective

Apply the documented Ruby ObjectSpace Memory Scanning for Flag Extraction (Tokyo Westerns 2016) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently reproduced or executed in a challenge environment.

## Indicators

- In Ruby sandbox challenges where direct variable access is blocked, use ObjectSpace.each_object to scan the entire heap for flag strings.
- Ruby ObjectSpace Memory Scanning for Flag Extraction (Tokyo Westerns 2016)
- Legacy 2-argument open() allows command injection: Key insight: Perl's 2-argument open() interprets mode characters in the filename itself. A leading or trailing pipe (|) causes co
- Perl open() RCE
- Web applications that compile user-supplied LaTeX (PDF generation services, scientific paper renderers) allow command execution via \input with pipe syntax.
- LaTeX Injection RCE (Hack.lu CTF 2012)
- Bypass via string concatenation in bracket notation: Key insight: JavaScript eval blocklists filtering keywords like require, process, or constructor are bypassed with string conca
- Server-Side JS eval Blocklist Bypass
- PHP's preg_replace() with the /e modifier evaluates the replacement string as PHP code. Combined with unserialize() on user-controlled input, craft a serialized object whose proper
- PHP preg replace /e Modifier RCE (PlaidCTF 2014)
- PHP backtick operator executes shell commands. When eval() input has a character limit, backticks provide shell execution in minimal characters.
- PHP Backtick Eval Under Character Limit (EasyCTF 2017)
- PHP's assert() evaluates string arguments as PHP code. When user input is concatenated into assert(), it enables code injection.
- PHP assert() String Evaluation Injection (CSAW CTF 2016)
- Service passes user input directly into a Prolog predicate call. Close the original predicate and inject additional Prolog goals for command execution.
- Prolog Injection (PoliCTF 2015)
- (0xClinic): Match user-supplied regex against file contents. Craft exponential-backtracking regexes that trigger only when a character matches.
- ReDoS as Timing Oracle
- Key insight: PHP cookies containing base64-encoded data are likely unserialize() targets. Craft a serialized object with a path property pointing to flag.txt or inject a POP chain
- PHP Deserialization from Cookies
- extract($_GET) or extract($_POST) overwrites internal PHP variables with user-supplied values, enabling database credential injection, path manipulation, or authentication bypass.
- PHP extract() / register globals Variable Overwrite (SecuInside 2013)
- XPath queries constructed from user input enable blind data extraction via boolean-based or content-length oracles.
- XPath Blind Injection (BaltCTF 2013)
- Proof/flag in custom response headers (e.g., x-archive-tag, x-flag): Key insight: Flags and proof codes hidden in custom HTTP response headers (e.g., x-flag, x-archive-tag) are inv
- HTTP Response Header Data Hiding
- Key insight: WebSocket handlers that directly map JSON properties to objects without whitelisting allow mass assignment. Add privileged fields like isAdmin, role, or balance to the
- WebSocket Mass Assignment
- (Sugar Heist): Spring Boot app with Thymeleaf template preview endpoint. WAF blocks standard file I/O classes (Runtime, ProcessBuilder, FileInputStream) but not Spring framework ut
- Thymeleaf SpEL SSTI + Spring FileCopyUtils WAF Bypass (ApoorvCTF 2026)
- (calc): A PHP sandbox passes user input to eval() only after a recursive regex /[^\W_]+\((?R)?\)/ verifies the string contains a single function call (identifier + parentheses). Th
- PHP eval() Function-Regex Bypass via current(getallheaders()) (RCTF 2018)
- A Python 3.6+ application evaluates user-controlled content inside an f-string template (f"... {user} ..."). Explicit quotes are filtered, so {FLAG} returns the flag's repr() but t
- Python f-string Format Injection Blind Extraction (Meepwn CTF Quals 2018)

## Tools

strings, git, python, file, curl

## Phases

### analysis: Recognize Python f-string Format Injection Blind Extraction (Meepwn CTF Quals 2018)

A Python 3.6+ application evaluates user-controlled content inside an f-string template (f"... {user} ..."). Explicit quotes are filtered, so {FLAG} returns the flag's repr() but the attacker cannot concatenate strings or call functions with string arguments.

### exploitation: Python f-string Format Injection Blind Extraction (Meepwn CTF Quals 2018)

Apply the documented python f-string format injection blind extraction (meepwn ctf quals 2018) technique with challenge-specific parameters and inspect the result.

```python
# The f-string spec lets you use comparisons and arithmetic inside {}.
# `FLAG > 'c'` evaluates to True or False depending on lexicographic order.
# `True or 14` short-circuits to True; False triggers the fallback 14 which
# is then formatted as hex ('e'). This turns the template into a one-bit
# oracle that reveals 'FLAG[0] > c' per request.
payload = "{FLAG>'c' or 14:x}"
# Request returns "True" or "e" — the attacker reads one comparison bit.
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-web/server-side-exec.md`
- Commit: `b616f89fcc3ffe8a40fbb086429a3db2a3df0b32`
- URL: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-web/server-side-exec.md#ruby-objectspace-memory-scanning-for-flag-extraction-tokyo-westerns-2016
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-web/server-side-exec.md
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-web/server-side-exec.md#perl-open-rce
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-web/server-side-exec.md#latex-injection-rce-hacklu-ctf-2012
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-web/server-side-exec.md#server-side-js-eval-blocklist-bypass
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-web/server-side-exec.md#php-preg-replace-e-modifier-rce-plaidctf-2014
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-web/server-side-exec.md#php-backtick-eval-under-character-limit-easyctf-2017
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-web/server-side-exec.md#php-assert-string-evaluation-injection-csaw-ctf-2016
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-web/server-side-exec.md#prolog-injection-polictf-2015
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-web/server-side-exec.md#redos-as-timing-oracle
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-web/server-side-exec.md#php-deserialization-from-cookies
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-web/server-side-exec.md#php-extract-register-globals-variable-overwrite-secuinside-2013
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-web/server-side-exec.md#xpath-blind-injection-baltctf-2013
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-web/server-side-exec.md#http-response-header-data-hiding
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-web/server-side-exec.md#websocket-mass-assignment
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-web/server-side-exec.md#thymeleaf-spel-ssti-spring-filecopyutils-waf-bypass-apoorvctf-2026
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-web/server-side-exec.md#php-eval-function-regex-bypass-via-currentgetallheaders-rctf-2018
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-web/server-side-exec.md#python-f-string-format-injection-blind-extraction-meepwn-ctf-quals-2018

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
